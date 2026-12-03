
#===========================================================
# This file tests the Process class to make sure process
# information is stored correctly and the calculations work
# as expected before using it in the scheduler.
#===========================================================

from src.process import Process


# Checks if a new process has the correct starting values
def test_process_creation():
    a = Process("A", 0, 3)

    assert a.name == "A"
    assert a.arrival_time == 0
    assert a.service_time == 3
    assert a.remaining_time == 3
    assert a.executed_time == 0
    assert a.start_time is None
    assert a.finish_time is None
    assert a.total_wait_time == 0


# Checks if a process can store its I/O operations
def test_process_io():
    b = Process("B", 2, 6, [(3, 2)])

    assert b.io_events == [(3, 2)]
    assert b.remaining_time == 6


# Checks if the process is marked complete once no CPU time remains
def test_process_completion():
    a = Process("A", 0, 3)

    assert not a.is_complete()

    # Simulate the process using up its CPU time
    a.remaining_time = 0

    assert a.is_complete()


# Checks the turnaround and normalized turnaround calculations
def test_turnaround_time():
    a = Process("A", 0, 3)

    # A process that hasn't finished should not have a turnaround time
    assert a.turnaround_time() is None
    assert a.normalized_turnaround() is None

    # Process A arrives at 0 and finishes at 3
    a.finish_time = 3

    assert a.turnaround_time() == 3
    assert a.normalized_turnaround() == 1.0


# Makes sure each process has its own I/O list
def test_io_lists_are_separate():
    a = Process("A", 0, 3)
    b = Process("B", 2, 6)

    a.io_events.append((2, 1))

    assert a.io_events == [(2, 1)]
    assert b.io_events == []
