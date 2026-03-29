#!/usr/bin/env python3
"""Suffix automaton — O(n) construction, substring queries."""
import sys

class State:
    def __init__(self):
        self.link = -1; self.length = 0; self.next = {}

class SuffixAutomaton:
    def __init__(self, s=""):
        self.states = [State()]; self.last = 0
        for c in s: self.extend(c)
    def extend(self, c):
        cur = len(self.states); self.states.append(State())
        self.states[cur].length = self.states[self.last].length + 1
        p = self.last
        while p != -1 and c not in self.states[p].next:
            self.states[p].next[c] = cur; p = self.states[p].link
        if p == -1:
            self.states[cur].link = 0
        else:
            q = self.states[p].next[c]
            if self.states[p].length + 1 == self.states[q].length:
                self.states[cur].link = q
            else:
                clone = len(self.states); self.states.append(State())
                self.states[clone].length = self.states[p].length + 1
                self.states[clone].next = dict(self.states[q].next)
                self.states[clone].link = self.states[q].link
                while p != -1 and self.states[p].next.get(c) == q:
                    self.states[p].next[c] = clone; p = self.states[p].link
                self.states[q].link = self.states[cur].link = clone
        self.last = cur
    def contains(self, t):
        cur = 0
        for c in t:
            if c not in self.states[cur].next: return False
            cur = self.states[cur].next[c]
        return True
    def count_distinct(self):
        return sum(self.states[i].length - self.states[self.states[i].link].length for i in range(1, len(self.states)))

def main():
    sa = SuffixAutomaton("abcbc")
    for s in ["abc","bcb","cb","abd","abcbc"]: print(f"  contains '{s}': {sa.contains(s)}")
    print(f"Distinct substrings: {sa.count_distinct()}")

if __name__ == "__main__": main()
