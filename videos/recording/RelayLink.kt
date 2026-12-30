package com.k1monfared.metronome.garmin
// Test only: carries the same messages to the Garmin simulator through a local relay.
import android.content.Context
import com.k1monfared.metronome.*
import java.net.Socket
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*
import org.json.*
class RelayLink : WatchLink {
    override val status = MutableStateFlow<LinkStatus>(LinkStatus.Searching)
    override val devices = MutableStateFlow<List<WatchDevice>>(emptyList())
    override val watchStates = MutableStateFlow<Map<Long, WatchState>>(emptyMap())
    @Volatile private var sock: Socket? = null
    @Volatile private var count = 0
    override fun start(context: Context) {
        Thread {
            while (true) try {
                val s = Socket("10.0.2.2", 7399); s.tcpNoDelay = true; sock = s
                status.value = LinkStatus.Ready; devices.value = listOf(WatchDevice(1L, "fēnix 8", true, true))
                s.getInputStream().bufferedReader().forEachLine { l ->
                    val o = JSONObject(l); val m = o.keys().asSequence().associateWith { o.get(it) }
                    parseState(listOf(m))?.let { count++; watchStates.value = mapOf(1L to it) }
                }
                Thread.sleep(500)
            } catch (e: Exception) { Thread.sleep(500) }
        }.start()
    }
    override suspend fun send(message: Map<String, Any>, to: Set<Long>): Map<Long, SendResult> = withContext(Dispatchers.IO) {
        val before = count
        val o = JSONObject(); message.forEach { (k, v) -> o.put(k, if (v is List<*>) JSONArray(v) else v) }
        sock?.getOutputStream()?.let { it.write((o.toString() + "\n").toByteArray()); it.flush() }
        var w = 0
        while (w < 4000) { if (count > before && watchStates.value[1L]?.let { confirms(message, it) } == true) return@withContext to.associateWith { SendResult.Delivered }; delay(50); w += 50 }
        to.associateWith { SendResult.Failed("The watch did not answer.") }
    }
    override fun stop() { sock?.close() }
}
