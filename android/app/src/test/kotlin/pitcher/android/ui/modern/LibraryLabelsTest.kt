package pitcher.android.ui.modern

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

class LibraryLabelsTest {

    @Test
    fun singularForOne() {
        assertEquals("1 song", songCountLabel(1))
    }

    @Test
    fun pluralForZero() {
        assertEquals("0 songs", songCountLabel(0))
    }

    @Test
    fun pluralForMany() {
        assertEquals("7 songs", songCountLabel(7))
    }

    @Test
    fun openSongAtAShiftedPitchCanBeSaved() {
        assertTrue(canSavePitchedFile(isOpen = true, openCents = 300, keptCount = 0))
    }

    @Test
    fun openSongAtTheOriginalNeedsAKeptPitch() {
        assertFalse(canSavePitchedFile(isOpen = true, openCents = 0, keptCount = 0))
        assertTrue(canSavePitchedFile(isOpen = true, openCents = 0, keptCount = 1))
    }

    @Test
    fun closedSongNeedsAKeptPitch() {
        assertFalse(canSavePitchedFile(isOpen = false, openCents = 500, keptCount = 0))
        assertTrue(canSavePitchedFile(isOpen = false, openCents = 0, keptCount = 2))
    }

    @Test
    fun renameTrimsBothFields() {
        assertEquals("Nava" to "Yad Bad", songRename("  Nava ", " Yad Bad  "))
    }

    @Test
    fun renameKeepsABlankArtistSoItCanBeCleared() {
        assertEquals("Nava" to "", songRename("Nava", "   "))
    }

    @Test
    fun renameRefusesABlankTitle() {
        assertNull(songRename("   ", "Yad Bad"))
    }
}
