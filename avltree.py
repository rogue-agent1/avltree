#!/usr/bin/env python3
"""AVL tree (self-balancing BST)."""
import sys
class Node:
    def __init__(self, k): self.k, self.l, self.r, self.h = k, None, None, 1
def height(n): return n.h if n else 0
def bal(n): return height(n.l)-height(n.r) if n else 0
def rot_r(y):
    x, y.l = y.l, y.l.r; x.r = y
    y.h = max(height(y.l),height(y.r))+1; x.h = max(height(x.l),height(x.r))+1
    return x
def rot_l(x):
    y, x.r = x.r, x.r.l; y.l = x
    x.h = max(height(x.l),height(x.r))+1; y.h = max(height(y.l),height(y.r))+1
    return y
def insert(n, k):
    if not n: return Node(k)
    if k < n.k: n.l = insert(n.l, k)
    else: n.r = insert(n.r, k)
    n.h = max(height(n.l),height(n.r))+1
    b = bal(n)
    if b>1 and k<n.l.k: return rot_r(n)
    if b<-1 and k>n.r.k: return rot_l(n)
    if b>1 and k>n.l.k: n.l=rot_l(n.l); return rot_r(n)
    if b<-1 and k<n.r.k: n.r=rot_r(n.r); return rot_l(n)
    return n
def inorder(n):
    if n: yield from inorder(n.l); yield n.k; yield from inorder(n.r)
root = None
for x in sys.argv[1:]: root = insert(root, int(x))
print(' '.join(map(str, inorder(root))))
