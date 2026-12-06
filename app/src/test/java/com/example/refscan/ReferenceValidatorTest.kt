package com.example.refscan

import com.example.refscan.ui.reference.ReferenceValidator
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNull
import org.junit.Test

class ReferenceValidatorTest {

    @Test
    fun validateProject_emptyProject_returnsError() {
        // Arrange & Act
        val result = ReferenceValidator.validateProject("")

        // Assert
        assertNotNull(result)
        assertEquals("Please select a target game project", result)
    }

    @Test
    fun validateNote_emptyNote_returnsError() {
        // Arrange & Act
        val result = ReferenceValidator.validateNote("")

        // Assert
        assertNotNull(result)
        assertEquals("Note cannot be empty", result)
    }

    @Test
    fun validateNote_boundary200Chars_returnsNull() {
        // Arrange (exactly 200 characters)
        val note200 = "A".repeat(200)

        // Act
        val result = ReferenceValidator.validateNote(note200)

        // Assert
        assertNull(result)
    }

    @Test
    fun validateNote_boundary201Chars_returnsError() {
        // Arrange (201 characters - boundary value error)
        val note201 = "A".repeat(201)

        // Act
        val result = ReferenceValidator.validateNote(note201)

        // Assert
        assertNotNull(result)
        assertEquals("Maximum 200 characters allowed", result)
    }

    @Test
    fun validateColorHex_invalidFormat_returnsError() {
        // Arrange
        val invalidHex = "#123"

        // Act
        val result = ReferenceValidator.validateColorHex(invalidHex)

        // Assert
        assertNotNull(result)
        assertEquals("Format must be valid Hex (e.g. #1A2B3C)", result)
    }

    @Test
    fun validateCrossField_shortNoteWhenProjectSelected_returnsError() {
        // Arrange (project selected, but note is too short < 5 chars)
        val projectId = "proj_1"
        val note = "Wet"

        // Act
        val result = ReferenceValidator.validateCrossField(projectId, note)

        // Assert
        assertNotNull(result)
        assertEquals("Please provide a descriptive note (min 5 chars) for the selected project", result)
    }
}