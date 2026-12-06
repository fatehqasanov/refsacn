package com.example.refscan

import com.example.refscan.domain.Project
import com.example.refscan.domain.Reference
import com.example.refscan.domain.ReferenceInput
import com.example.refscan.domain.ReferenceRepository
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.MutableStateFlow

class FakeReferenceRepository : ReferenceRepository {

    val referencesFlow = MutableStateFlow<List<Reference>>(emptyList())
    val addedInputs = mutableListOf<ReferenceInput>()
    val updatedInputs = mutableMapOf<String, ReferenceInput>()
    val deletedIds = mutableListOf<String>()

    var addCallsCount = 0
    var updateCallsCount = 0
    var deleteCallsCount = 0

    var shouldReturnError = false
    var errorMessage = "Database error"

    override fun observeMyReferences(): Flow<List<Reference>> = referencesFlow

    override suspend fun getReference(id: String): Result<Reference> {
        if (shouldReturnError) return Result.failure(RuntimeException(errorMessage))
        val ref = referencesFlow.value.find { it.id == id }
            ?: Reference(id = id, projectId = "p1", projectName = "Cyberpunk Alley Level", note = "Wet asphalt notes")
        return Result.success(ref)
    }

    override suspend fun getProjects(): Result<List<Project>> {
        if (shouldReturnError) return Result.failure(RuntimeException(errorMessage))
        return Result.success(
            listOf(
                Project("proj_1", "Cyberpunk Alley Level", "Unreal Engine 5"),
                Project("proj_2", "Overgrown Ruin Environment", "Unity")
            )
        )
    }

    override suspend fun addReference(input: ReferenceInput): Result<String> {
        addCallsCount++
        if (shouldReturnError) return Result.failure(RuntimeException(errorMessage))
        addedInputs.add(input)
        val newRef = Reference(
            id = "new_ref_${addedInputs.size}",
            ownerId = "owner_123",
            projectId = input.projectId,
            projectName = input.projectName,
            note = input.note,
            colorHex = input.colorHex,
            rating = input.rating,
            status = "pending"
        )
        referencesFlow.value = referencesFlow.value + newRef
        return Result.success(newRef.id)
    }

    override suspend fun updateReference(id: String, input: ReferenceInput): Result<Unit> {
        updateCallsCount++
        if (shouldReturnError) return Result.failure(RuntimeException(errorMessage))
        updatedInputs[id] = input
        return Result.success(Unit)
    }

    override suspend fun deleteReference(id: String): Result<Unit> {
        deleteCallsCount++
        if (shouldReturnError) return Result.failure(RuntimeException(errorMessage))
        deletedIds.add(id)
        referencesFlow.value = referencesFlow.value.filter { it.id != id }
        return Result.success(Unit)
    }
}