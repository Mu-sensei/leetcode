from collections import OrderedDict

class LRUCache(object):
    def __init__(self, capacity):
        self.cap = capacity
        self.mp = OrderedDict()

    def get(self, key):
        if key not in self.mp:
            return -1
        val = self.mp.pop(key)
        self.mp[key] = val
        return val

    def put(self, key, value):
        if key in self.mp:
            self.mp.pop(key)
        self.mp[key] = value
        if len(self.mp) > self.cap:
            self.mp.popitem(last=False)
