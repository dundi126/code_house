class IntegerContainer:

    def __init__(self):
        """
        Initialize the container.
        """
        self.container = []
        self.snapshots = {}
        self.snapshots_id = 0

    # ==========================================
    # LEVEL 1 — Basic Container Operations
    # ==========================================

    def add(self, value: int) -> int:
        """Add a value and return the new size."""
        self.container.append(value)
        return len(self.container)

    def delete(self, value: int) -> bool:
        """Remove the first occurrence of a value."""
        if value in self.container:
            self.container.remove(value)
            return True
        return False

    def contains(self, value: int) -> bool:
        """Check whether a value exists."""
        return value in self.container

    def size(self) -> int:
        """Return the number of stored elements."""
        return len(self.container)

    def get_all(self) -> list[int]:
        """Return a copy of all stored elements."""
        return self.container.copy()

    def clear(self) -> None:
        """Remove all elements from the container."""
        self.container.clear()

    # ==========================================
    # LEVEL 2 — Statistical Operations
    # ==========================================

    def get_min(self) -> int | None:
        """Return the minimum value."""
        if not self.container:
            return None
        return min(self.container)

    def get_max(self) -> int | None:
        """Return the maximum value."""
        if not self.container:
            return None
        return max(self.container)

    def get_sum(self) -> int:
        """Return the sum of all elements."""
        return sum(self.container)

    def get_average(self) -> float | None:
        """Return the average rounded to two decimals."""
        if not self.container:
            return None
        return round(sum(self.container)/len(self.container),2)

    def get_median(self) -> int:
        """
        Return the lower median.
        Raise RuntimeError if the container is empty.
        """
        sorted_container = sorted(self.container)
        if not self.container:
            raise RuntimeError
        lenght = len(self.container)
        if lenght == 2:
            return sorted_container[0]
        if lenght%2 == 0:
            index = int(lenght/2) - 1
            return sorted_container[index]
        return sorted_container[int(lenght/2)]

    def count(self, value: int) -> int:
        """Return the number of occurrences of a value."""
        return self.container.count(value)

    # ==========================================
    # LEVEL 3 — Advanced List Operations
    # ==========================================

    def get_top_k(self, k: int) -> list[int]:
        """Return the largest k values in descending order."""
        if k <= 0: return []

        sorted_order = sorted(self.container, reverse=True)
        return sorted_order[:k]

    def get_bottom_k(self, k: int) -> list[int]:
        """Return the smallest k values in ascending order."""
        if k <= 0: return []

        sorted_order = sorted(self.container)
        return sorted_order[:k]

        

    def get_recent(self, k: int) -> list[int]:
        """Return the last k values in reverse insertion order."""
        if k <= 0: return []
        return self.container[-k:][::-1]

    def get_range(
        self,
        min_val: int,
        max_val: int
    ) -> list[int]:
        """Return values within the inclusive range."""
        if min_val > max_val:
            return []
        res = []
        for value in self.container:
            if value <= max_val and value >= min_val:
                res.append(value)
        return res


    def get_unique(self) -> list[int]:
        """Return unique values in first occurrence order."""
        return list(dict.fromkeys(self.container))

    def remove_all(self, value: int) -> int:
        """Remove all occurrences and return the removal count."""
        count_value = self.container.count(value)
        for _ in range(count_value):
            self.container.remove(value)
        return count_value

    # ==========================================
    # LEVEL 4 — State Management and Snapshots
    # ==========================================

    def create_snapshot(self) -> int:
        """Save the current state and return its snapshot ID."""
        self.snapshots_id+=1
        self.snapshots[self.snapshots_id] = self.container.copy()
        return self.snapshots_id
        

    def get_snapshot(
        self,
        snapshot_id: int
    ) -> list[int] | None:
        """Return a copy of the saved snapshot."""
        if snapshot_id not in self.snapshots:
            return None
        return self.snapshots[snapshot_id].copy()


    def restore_snapshot(self, snapshot_id: int) -> bool:
        """Restore the container to a previously saved state."""
        if snapshot_id not in self.snapshots:
            return False
        self.container = self.snapshots[snapshot_id].copy()
        return True
        

    def delete_snapshot(self, snapshot_id: int) -> bool:
        """Delete an existing snapshot."""
        if snapshot_id not in self.snapshots:
            return False
        del self.snapshots[snapshot_id]
        return True

    def list_snapshots(self) -> list[int]:
        """Return existing snapshot IDs in ascending order."""
        return list(self.snapshots.keys())