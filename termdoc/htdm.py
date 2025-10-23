import collections


class HTDM:
    def __init__(self):
        self.counters = []

    def get_or_create_counter(self, depth):
        while depth > len(self.counters) - 1:
            self.counters.append(collections.defaultdict(collections.Counter))
        return self.counters[depth]

    def increment_count(self, address, term, count):
        while True:
            depth = len(address)
            self.get_or_create_counter(depth)[address][term] += count
            if depth == 0:
                break
            address = address[:-1]

    def load(self, filename, field_sep='\t', address_sep='.'):
        """TODO: Implement this function"""
        with open(filename, 'r') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
            
                parts = line.split(field_sep)
                if len(parts) != 3:
                    continue
                
                address_str, term, count_str = parts
            
                # Convert address string to tuple
                if address_str:
                    address = tuple(address_str.split(address_sep))
                else:
                    address = ()
            
                # Convert count to integer
                count = int(count_str)
            
                # Increment the count for this address/term combination
                self.increment_count(address, term, count)

    def get_counts(self, prefix=()):
        depth = len(prefix)
        return self.counters[depth][prefix]

    def prune(self, level):
        self.counters = self.counters[:level]

    def leaves(self):
        return self.counters[-1]

    def leaf_entries(self):
        for document, counter in self.leaves().items():
            for term, count in counter.items():
                yield document, term, count

    def graft(self, prefix, subtree):
        for address, term, count in subtree.leaf_entries():
            self.increment_count(prefix + address, term, count)
