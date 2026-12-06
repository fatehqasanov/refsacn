package com.example.refscan

import com.example.refscan.domain.Project
import com.example.refscan.ui.reference.ReferenceEditViewModel
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test

class ReferenceEditViewModelTest {

    @get:Rule
    val mainDispatcherRule = MainDispatcherRule()

    private val fakeRepo = FakeReferenceRepository()

    @Test
    fun save_invalidInput_showsError_andDoesNotCallRepository() {
        // Arrange
        val viewModel = ReferenceEditViewModel(referenceId = null, repository = fakeRepo)

        // Act (leave fields empty and save)
        viewModel.save()

        // Assert
        val state = viewModel.uiState.value
        assertNotNull(state.projectError)
        assertNotNull(state.noteError)
        assertEquals(0, fakeRepo.addCallsCount)
    }

    @Test
    fun save_validInput_callsAddReference_andReportsSuccess() {
        // Arrange
        val viewModel = ReferenceEditViewModel(referenceId = null, repository = fakeRepo)
        val project = Project("proj_1", "Cyberpunk Alley Level", "Unreal Engine 5")

        // Act
        viewModel.onProjectSelected(project)
        viewModel.onNoteChanged("Wet asphalt roughness & puddle reflection")
        viewModel.onColorHexChanged("#1A2B3C")
        viewModel.onRatingChanged(5)
        viewModel.save()

        // Assert
        val state = viewModel.uiState.value
        assertTrue(state.isSaved)
        assertEquals(1, fakeRepo.addCallsCount)
        assertEquals("Wet asphalt roughness & puddle reflection", fakeRepo.addedInputs[0].note)
    }

    @Test
    fun save_repositoryError_showsReadableErrorInState() {
        // Arrange
        fakeRepo.shouldReturnError = true
        fakeRepo.errorMessage = "Network timeout"
        val viewModel = ReferenceEditViewModel(referenceId = null, repository = fakeRepo)
        val project = Project("proj_1", "Cyberpunk Alley Level", "Unreal Engine 5")

        // Act
        viewModel.onProjectSelected(project)
        viewModel.onNoteChanged("Valid asphalt roughness note")
        viewModel.onColorHexChanged("#1A2B3C")
        viewModel.save()

        // Assert
        val state = viewModel.uiState.value
        assertEquals("Network timeout", state.generalError)
    }

    @Test
    fun loadReference_existingId_populatesUiStateCorrectly() {
        // Arrange & Act
        val viewModel = ReferenceEditViewModel(referenceId = "ref_123", repository = fakeRepo)

        // Assert
        val state = viewModel.uiState.value
        assertEquals("p1", state.selectedProjectId)
        assertEquals("Cyberpunk Alley Level", state.selectedProjectName)
        assertEquals("Wet asphalt notes", state.note)
    }

    @Test
    fun save_existingReference_callsUpdateReference() {
        // Arrange
        val viewModel = ReferenceEditViewModel(referenceId = "ref_123", repository = fakeRepo)
        val project = Project("proj_1", "Cyberpunk Alley Level", "Unreal Engine 5")

        // Act
        viewModel.onProjectSelected(project)
        viewModel.onNoteChanged("Updated asphalt roughness note")
        viewModel.onColorHexChanged("#1A2B3C")
        viewModel.save()

        // Assert
        assertEquals(1, fakeRepo.updateCallsCount)
        assertEquals("Updated asphalt roughness note", fakeRepo.updatedInputs["ref_123"]?.note)
    }

    @Test
    fun onProjectSelected_updatesSelectedProjectInState() {
        // Arrange
        val viewModel = ReferenceEditViewModel(referenceId = null, repository = fakeRepo)
        val project = Project("proj_2", "Overgrown Ruin Environment", "Unity")

        // Act
        viewModel.onProjectSelected(project)

        // Assert
        val state = viewModel.uiState.value
        assertEquals("proj_2", state.selectedProjectId)
        assertEquals("Overgrown Ruin Environment", state.selectedProjectName)
    }
}