package pitcher.android.ui.modern

internal fun songCountLabel(count: Int): String =
    if (count == 1) "1 song" else "$count songs"

/**
 * Whether the Library's "Save pitched file" can open the save sheet: the open
 * song needs a shifted pitch or a kept one, and a closed song a kept one.
 */
internal fun canSavePitchedFile(isOpen: Boolean, openCents: Int, keptCount: Int): Boolean =
    keptCount > 0 || (isOpen && openCents != 0)

/** The trimmed title and artist to save, or null while the title is blank. */
internal fun songRename(title: String, artist: String): Pair<String, String>? {
    val t = title.trim()
    if (t.isEmpty()) return null
    return t to artist.trim()
}
