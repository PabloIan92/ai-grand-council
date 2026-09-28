# 🏗️ Software Architecture & Refactoring Directive

## Context & Core Problem
The current codebase has accrued technical debt, excessive recomposition or rendering jank, or tight coupling between business logic and UI presentation.

## Mandate for the Council
Audit the codebase across specialized architectural dimensions:
1. **Concurrency & Memory Leaks:** Analyze coroutines, background worker threads, and memory lifecycle.
2. **Deterministic State Flow:** Ensure unidirectional data flow (MVI/MVVM) where state transitions are pure functions.
3. **Rendering Performance:** Optimize draw calls, vector canvas operations, and zero-allocation frame loops.
4. **Extensibility Benchmark:** Can new entities, levels, or features be added purely via data catalogs without modifying core engine code?
