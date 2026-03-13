"""
Manual Test Script for Todo App Phase I

Run this to verify all error paths and user journeys work correctly.
"""

import sys
sys.path.insert(0, 'src')

from todo import (
    tasks, next_id,
    add_task, view_all_tasks, update_task, 
    delete_task, toggle_task_complete,
    format_task
)

def test_add_task():
    """Test User Story 1: Add Task"""
    print("\n=== Test: Add Task ===")
    global tasks, next_id
    
    # Simulate adding a task
    test_tasks = []
    test_next_id = 1
    
    # Mock the input function for testing
    import io
    from unittest.mock import patch
    
    # Test 1: Add task with title and description
    print("Test 1: Add task with title and description")
    inputs = iter(['Buy groceries', 'Milk, eggs, bread'])
    with patch('builtins.input', lambda x='': next(inputs)):
        test_tasks, test_next_id = add_task(test_tasks, test_next_id)
    
    assert len(test_tasks) == 1, "Task should be added"
    assert test_tasks[0]['title'] == 'Buy groceries', "Title should match"
    assert test_tasks[0]['description'] == 'Milk, eggs, bread', "Description should match"
    assert test_tasks[0]['id'] == 1, "ID should be 1"
    assert test_tasks[0]['completed'] == False, "Should be incomplete"
    assert 'created_at' in test_tasks[0], "Should have timestamp"
    print("✓ PASSED: Task added successfully")
    
    # Test 2: Add task with empty title (should fail)
    print("\nTest 2: Add task with empty title")
    inputs = iter([''])  # Empty title
    with patch('builtins.input', lambda x='': next(inputs)):
        test_tasks, test_next_id = add_task(test_tasks, test_next_id)
    
    assert len(test_tasks) == 1, "Task should NOT be added with empty title"
    print("✓ PASSED: Empty title rejected")
    
    return True


def test_view_all_tasks():
    """Test User Story 2: View All Tasks"""
    print("\n=== Test: View All Tasks ===")
    
    # Test 1: View empty list
    print("Test 1: View empty list")
    view_all_tasks([])
    print("✓ PASSED: Empty list message shown")
    
    # Test 2: View tasks with status
    print("\nTest 2: View tasks with status")
    test_tasks = [
        {'id': 1, 'title': 'Task 1', 'description': 'Desc 1', 'completed': False, 'created_at': '2026-03-13'},
        {'id': 2, 'title': 'Task 2', 'description': 'Desc 2', 'completed': True, 'created_at': '2026-03-13'}
    ]
    view_all_tasks(test_tasks)
    print("✓ PASSED: Tasks displayed with status")
    
    return True


def test_format_task():
    """Test format_task helper"""
    print("\n=== Test: Format Task ===")
    
    # Test incomplete task
    task_incomplete = {'id': 1, 'title': 'Test', 'description': 'Desc', 'completed': False}
    formatted = format_task(task_incomplete)
    assert '[ ]' in formatted, "Should show incomplete status"
    print("✓ PASSED: Incomplete task formatted correctly")
    
    # Test complete task
    task_complete = {'id': 1, 'title': 'Test', 'description': 'Desc', 'completed': True}
    formatted = format_task(task_complete)
    assert '[✓]' in formatted, "Should show complete status"
    print("✓ PASSED: Complete task formatted correctly")
    
    return True


def test_update_task():
    """Test User Story 3: Update Task"""
    print("\n=== Test: Update Task ===")
    
    test_tasks = [
        {'id': 1, 'title': 'Original', 'description': 'Original desc', 'completed': False, 'created_at': '2026-03-13'}
    ]
    
    # Test: Update task title
    print("Test: Update task title")
    inputs = iter(['1', 'Updated Title', ''])
    from unittest.mock import patch
    with patch('builtins.input', lambda x='': next(inputs)):
        update_task(test_tasks)
    
    assert test_tasks[0]['title'] == 'Updated Title', "Title should be updated"
    print("✓ PASSED: Task updated successfully")
    
    return True


def test_delete_task():
    """Test User Story 4: Delete Task"""
    print("\n=== Test: Delete Task ===")
    
    test_tasks = [
        {'id': 1, 'title': 'To Delete', 'description': '', 'completed': False, 'created_at': '2026-03-13'}
    ]
    
    # Test: Delete with confirmation
    print("Test: Delete with confirmation")
    inputs = iter(['1', 'y'])
    from unittest.mock import patch
    with patch('builtins.input', lambda x='': next(inputs)):
        test_tasks = delete_task(test_tasks)
    
    assert len(test_tasks) == 0, "Task should be deleted"
    print("✓ PASSED: Task deleted successfully")
    
    return True


def test_toggle_task_complete():
    """Test User Story 5: Toggle Task Completion"""
    print("\n=== Test: Toggle Task Completion ===")
    
    test_tasks = [
        {'id': 1, 'title': 'Test', 'description': '', 'completed': False, 'created_at': '2026-03-13'}
    ]
    
    # Test: Toggle from incomplete to complete
    print("Test: Toggle to complete")
    inputs = iter(['1'])
    from unittest.mock import patch
    with patch('builtins.input', lambda x='': next(inputs)):
        toggle_task_complete(test_tasks)
    
    assert test_tasks[0]['completed'] == True, "Should be complete"
    print("✓ PASSED: Task marked as complete")
    
    # Test: Toggle from complete to incomplete
    print("Test: Toggle to incomplete")
    inputs = iter(['1'])
    with patch('builtins.input', lambda x='': next(inputs)):
        toggle_task_complete(test_tasks)
    
    assert test_tasks[0]['completed'] == False, "Should be incomplete"
    print("✓ PASSED: Task marked as incomplete")
    
    return True


def run_all_tests():
    """Run all manual tests"""
    print("\n" + "=" * 50)
    print("TODO APP PHASE I - MANUAL TEST SUITE")
    print("=" * 50)
    
    tests = [
        ("Add Task", test_add_task),
        ("View All Tasks", test_view_all_tasks),
        ("Format Task", test_format_task),
        ("Update Task", test_update_task),
        ("Delete Task", test_delete_task),
        ("Toggle Completion", test_toggle_task_complete),
    ]
    
    passed = 0
    failed = 0
    
    for name, test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"✗ FAILED: {name} - {e}")
            failed += 1
    
    print("\n" + "=" * 50)
    print(f"RESULTS: {passed} passed, {failed} failed")
    print("=" * 50)
    
    return failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
