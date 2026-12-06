package com.example.refscan

import com.example.refscan.domain.Reference
import com.example.refscan.ui.reference.ReferenceListUiState
import org.junit.Assert.assertEquals
import org.junit.Test

class ReferenceListUiStateTest {

    private val sampleReferences = listOf(
        Reference("1", "uid1", "p1", "Cyberpunk Alley Level", "Wet asphalt roughness", "#1A2B3C", 5, "active"),
        Reference("2", "uid1", "p2", "Overgrown Ruin Environment", "Mossy stone brick normal map", "#2A7B3C", 4, "archived"),
        Reference("3", "uid1", "p3", "Medieval Castle Interior", "Aged oak wood grain", "#B46428", 5, "active")
    )

    @Test
    fun filteredReferences_bySearchQuery_filtersCorrectly() {
        // Arrange
        val state = ReferenceListUiState(
            references = sampleReferences,
            searchQuery = "asphalt"
        )

        // Act
        val filtered = state.filteredReferences

        // Assert
        assertEquals(1, filtered.size)
        assertEquals("Cyberpunk Alley Level", filtered[0].projectName)
    }

    @Test
    fun filteredReferences_byStatusFilter_filtersCorrectly() {
        // Arrange
        val state = ReferenceListUiState(
            references = sampleReferences,
            statusFilter = "archived"
        )

        // Act
        val filtered = state.filteredReferences

        // Assert
        assertEquals(1, filtered.size)
        assertEquals("Overgrown Ruin Environment", filtered[0].projectName)
    }

    @Test
    fun statsSummary_computesActiveAndArchivedCountsCorrectly() {
        // Arrange
        val state = ReferenceListUiState(references = sampleReferences)

        // Act & Assert
        assertEquals(2, state.activeCount)
        assertEquals(1, state.archivedCount)
        assertEquals("2 active · 1 archived", state.statsSummary)
    }
}