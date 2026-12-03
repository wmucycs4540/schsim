#===========================================================
# This file contains the process class, which is used to represent
# each process in the scheduling simulation. It holds information
# about the process's behavior and state during execution.
#============================================================

from dataclasses import dataclass, field


@dataclass
class Process:

    name: str
    arrival_time: int
    service_time: int

    # Stores any I/O operations and how long they take
    io_events: list[tuple[int, int]] = field(default_factory=list)

    # Keeps track of the process while it's running
    remaining_time: int = field(init=False)
    executed_time: int = 0
    start_time: int | None = None
    finish_time: int | None = None
    total_wait_time: int = 0

    def __post_init__(self):
        # Sets the remaining time to the original service time
        self.remaining_time = self.service_time

    def is_complete(self):
        # Checks if the process has finished running
        return self.remaining_time == 0

    def turnaround_time(self):
        # Calculates how long the process was in the system
        if self.finish_time is None:
            return None

        return self.finish_time - self.arrival_time

    def normalized_turnaround(self):
        # Compares the turnaround time to the required service time
        turnaround = self.turnaround_time()

        if turnaround is None:
            return None

        return turnaround / self.service_time
