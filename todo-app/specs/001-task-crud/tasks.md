# Tasks: Task CRUD Operations

**Input**: Design documents from `specs/001-task-crud/`
**Prerequisites**: plan.md ✅, spec.md ✅, data-model.md ✅, contracts/ ✅

**Tests**: Manual testing only - constitution prohibits external test frameworks

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/` at repository root
- Paths: `src/main.py` (entry point), `src/todo.py` (all logic)

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create src/ directory structure
- [X] T002 [P] Create src/main.py entry point file (empty)
- [X] T003 [P] Create src/todo.py logic file (empty)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 [P] Implement global state in src/todo.py: tasks = [], next_id = 1
- [X] T005 [P] Implement get_non_empty_string() helper in src/todo.py
- [X] T006 [P] Implement get_valid_task_id() helper in src/todo.py
- [X] T007 [P] Implement format_task() helper in src/todo.py
- [X] T008 [P] Implement get_confirmation() helper in src/todo.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Implement task creation with title and optional description

**Independent Test**: Launch app, select "Add Task", enter title and description, verify task appears with ID and timestamp

### Implementation for User Story 1

- [X] T009 [P] [US1] Implement add_task() function in src/todo.py
- [X] T010 [US1] Add title validation with error message "Error: Title cannot be empty." in add_task()
- [X] T011 [US1] Add auto-generated ID and timestamp in add_task()

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P2)

**Goal**: Implement viewing all tasks with status indicators

**Independent Test**: Add multiple tasks, select "View All Tasks", verify all display with correct IDs, titles, descriptions, and [✓]/[ ] status

### Implementation for User Story 2

- [X] T012 [P] [US2] Implement view_all_tasks() function in src/todo.py
- [X] T013 [US2] Add empty list check with message "No tasks found. Add one first!" in view_all_tasks()
- [X] T014 [US2] Format output with status indicator [✓] for complete, [ ] for incomplete

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task (Priority: P3)

**Goal**: Implement updating task title or description by ID

**Independent Test**: Create a task, select "Update Task", enter ID and new title, verify changes appear when viewing tasks

### Implementation for User Story 3

- [X] T015 [P] [US3] Implement update_task() function in src/todo.py
- [X] T016 [US3] Add ID validation with error "Error: Task ID {id} not found." in update_task()
- [X] T017 [US3] Add title validation keeping original if empty in update_task()

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Delete Task (Priority: P4)

**Goal**: Implement deleting a task by ID with confirmation

**Independent Test**: Create a task, select "Delete Task", enter ID, confirm with 'y', verify task is removed

### Implementation for User Story 4

- [X] T018 [P] [US4] Implement delete_task() function in src/todo.py
- [X] T019 [US4] Add ID validation with error "Error: Task ID {id} not found." in delete_task()
- [X] T020 [US4] Add confirmation prompt "Are you sure? (y/n):" in delete_task()

**Checkpoint**: User Stories 1-4 should now be independently functional

---

## Phase 7: User Story 5 - Toggle Task Completion (Priority: P5)

**Goal**: Implement toggling task completion status by ID

**Independent Test**: Create a task, select "Mark Task Complete / Incomplete", enter ID, verify status toggles between [✓] and [ ]

### Implementation for User Story 5

- [X] T021 [P] [US5] Implement toggle_task_complete() function in src/todo.py
- [X] T022 [US5] Add ID validation with error "Error: Task ID {id} not found." in toggle_task_complete()
- [X] T023 [US5] Flip completed boolean: task["completed"] = not task["completed"]

**Checkpoint**: All 5 user stories should now be independently functional

---

## Phase 8: Menu System & Entry Point

**Purpose**: Wire up all functions to the menu-driven interface

- [X] T024 [P] Implement display_menu() function in src/todo.py with exact menu structure from constitution
- [X] T025 [P] Implement get_menu_choice() function in src/todo.py with validation
- [X] T026 Add menu choice validation with error "Error: Please enter 1-6." in get_menu_choice()
- [X] T027 [P] Implement main() function in src/main.py that imports and runs todo.py functions
- [X] T028 Wire up menu dispatcher in main() to call correct functions based on user choice (1-6)

**Checkpoint**: Complete application with all features accessible via menu

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T029 [P] Add docstrings to all functions in src/todo.py (per constitution Code Quality)
- [X] T030 [P] Verify all functions are ≤30 lines (per constitution Code Quality)
- [X] T031 [P] Test all error paths: empty title, invalid ID, invalid menu choice, empty list
- [X] T032 [P] Test complete user journey: add → view → update → toggle → delete
- [X] T033 [P] Create README.md with setup instructions
- [X] T034 [P] Create CLAUDE.md (or AGENTS.md) with agent behavior rules from constitution

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User stories can proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4 → P5)
- **Menu System (Phase 8)**: Depends on all user stories completion
- **Polish (Phase 9)**: Depends on Menu System completion

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Independent
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Independent
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Independent
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - Independent

### Within Each User Story

- Helper functions (Phase 2) before story implementation
- Core function implementation before validation/error handling
- Story complete before moving to next priority

### Parallel Opportunities

- **Phase 1**: T002, T003 can run in parallel (different files)
- **Phase 2**: T004, T005, T006, T007, T008 can ALL run in parallel (different functions, same file but independent)
- **Phase 3-7**: All user story phases can run in parallel once Phase 2 is complete (different functions)
- **Phase 8**: T024, T025, T027 can run in parallel (different functions)
- **Phase 9**: T029, T030, T031, T032, T033, T034 can run in parallel

---

## Parallel Example: Foundational Phase

```bash
# Launch all helper function implementations together:
Task: "T005 [P] Implement get_non_empty_string() helper in src/todo.py"
Task: "T006 [P] Implement get_valid_task_id() helper in src/todo.py"
Task: "T007 [P] Implement format_task() helper in src/todo.py"
Task: "T008 [P] Implement get_confirmation() helper in src/todo.py"
```

## Parallel Example: User Stories

```bash
# Once Phase 2 is complete, all user stories can proceed in parallel:
Task: "T009 [P] [US1] Implement add_task() function in src/todo.py"
Task: "T012 [P] [US2] Implement view_all_tasks() function in src/todo.py"
Task: "T015 [P] [US3] Implement update_task() function in src/todo.py"
Task: "T018 [P] [US4] Implement delete_task() function in src/todo.py"
Task: "T021 [P] [US5] Implement toggle_task_complete() function in src/todo.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T003)
2. Complete Phase 2: Foundational (T004-T008)
3. Complete Phase 3: User Story 1 (T009-T011)
4. **STOP and VALIDATE**: Test adding tasks independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 (Add Task) → Test independently → Demo (MVP!)
3. Add User Story 2 (View Tasks) → Test independently → Demo
4. Add User Story 3 (Update Task) → Test independently → Demo
5. Add User Story 4 (Delete Task) → Test independently → Demo
6. Add User Story 5 (Toggle Complete) → Test independently → Demo
7. Complete Menu System (Phase 8) → Full app functional
8. Complete Polish (Phase 9) → Production ready

### Single Developer Strategy

Since this is a single-file application:

1. Complete Phases 1-2: Setup + Foundational
2. Implement user stories in priority order (P1 → P2 → P3 → P4 → P5)
3. Complete Phase 8: Menu System
4. Complete Phase 9: Polish & validation

### Parallel Team Strategy

With multiple developers working on different functions:

1. Developer A: Phases 1-2 (Setup + Foundational)
2. Once Phase 2 complete, split user stories:
   - Developer A: User Story 1 + User Story 2
   - Developer B: User Story 3 + User Story 4
   - Developer C: User Story 5 + Phase 8 (Menu)
3. All developers: Phase 9 (Polish) in parallel

---

## Task Summary

| Phase | Description | Task Count |
|-------|-------------|------------|
| Phase 1 | Setup | 3 |
| Phase 2 | Foundational | 5 |
| Phase 3 | User Story 1 (Add) | 3 |
| Phase 4 | User Story 2 (View) | 3 |
| Phase 5 | User Story 3 (Update) | 3 |
| Phase 6 | User Story 4 (Delete) | 3 |
| Phase 7 | User Story 5 (Toggle) | 3 |
| Phase 8 | Menu System | 5 |
| Phase 9 | Polish | 6 |
| **Total** | | **34 tasks** |

**Parallel Opportunities**: 18 tasks marked [P] can run in parallel
**MVP Scope**: Phases 1-3 (11 tasks) - Add Task functionality only

---

## Notes

- [P] tasks = different functions, no dependencies within phase
- [Story] label maps task to specific user story for traceability
- Each user story is independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- All code in src/todo.py (per constitution)
- Entry point only in src/main.py (per constitution)
- No external test frameworks - manual testing only (per constitution)
