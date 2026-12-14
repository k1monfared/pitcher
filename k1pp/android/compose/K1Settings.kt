package k1pp

import android.content.ActivityNotFoundException
import android.content.Context
import android.content.Intent
import android.net.Uri
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp

// The About and Support sections of Settings, the same in every k1 app. The words and links are the ones in
// tokens/support.json, and a kit test fails if this file drifts from that file. Do not edit this copy inside an
// app repo, change it in the kit and run sync.sh. See spec/settings.log.

private const val OWNER = "k1monfared"

private data class SupportLink(val name: String, val blurb: String, val url: String)

private val SUPPORT_LINKS = listOf(
    SupportLink("Ko-fi", "One-time or monthly. No account needed.", "https://ko-fi.com/k1monfared"),
    SupportLink("GitHub Sponsors", "One-time or recurring, through GitHub.", "https://github.com/sponsors/k1monfared"),
    SupportLink("Patreon", "Ongoing monthly support.", "https://www.patreon.com/cw/k1monfared"),
)

private fun open(context: Context, url: String) {
    try {
        context.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(url)).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK))
    } catch (_: ActivityNotFoundException) {
        // No browser installed, nothing to open.
    }
}

/** The app's name and version, where its source is and where to report a problem. [repo] is the GitHub repository name. */
@Composable
fun K1AboutSection(appName: String, version: String, repo: String, modifier: Modifier = Modifier) {
    val context = LocalContext.current
    Column(modifier.fillMaxWidth(), verticalArrangement = Arrangement.spacedBy(8.dp)) {
        Text("About", style = MaterialTheme.typography.titleMedium, color = MaterialTheme.colorScheme.primary)
        Text(appName, style = MaterialTheme.typography.titleMedium)
        Text("Version $version", style = MaterialTheme.typography.bodyMedium)
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            OutlinedButton(onClick = { open(context, "https://github.com/$OWNER/$repo") }) { Text("Source code") }
            OutlinedButton(onClick = { open(context, "https://github.com/$OWNER/$repo/issues") }) { Text("Report an issue") }
        }
    }
}

/** One tappable card for each way to support the author, each opening its page in the browser. */
@Composable
fun K1SupportSection(appName: String, modifier: Modifier = Modifier) {
    val context = LocalContext.current
    Column(modifier.fillMaxWidth(), verticalArrangement = Arrangement.spacedBy(8.dp)) {
        Text("Support $appName", style = MaterialTheme.typography.titleMedium, color = MaterialTheme.colorScheme.primary)
        Text(
            "$appName is free, with no ads or tracking. If it helps you, you can support its development. " +
                "Sharing it or reporting a bug helps too.",
            style = MaterialTheme.typography.bodySmall,
        )
        SUPPORT_LINKS.forEach { link ->
            Surface(
                shape = RoundedCornerShape(14.dp),
                color = MaterialTheme.colorScheme.surfaceVariant,
                modifier = Modifier.fillMaxWidth().clickable { open(context, link.url) },
            ) {
                Row(Modifier.padding(horizontal = 16.dp, vertical = 12.dp), verticalAlignment = Alignment.CenterVertically) {
                    Column(Modifier.weight(1f)) {
                        Text(link.name, style = MaterialTheme.typography.titleSmall, fontWeight = FontWeight.SemiBold)
                        Text(link.blurb, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                    Text("→", style = MaterialTheme.typography.titleMedium, color = MaterialTheme.colorScheme.primary)
                }
            }
        }
    }
}
