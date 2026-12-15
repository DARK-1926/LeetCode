class Node():
    def __init__(self,key=0,value=0):
        self.key=key
        self.value=value
        self.next=None
        self.prev=None
class LRUCache(object):
    def __init__(self, capacity):
        """
        :type capacity: int
        """
        self.capacity=capacity
        self.dic={}
        self.head=Node()
        self.tail=Node()
        self.head.next=self.tail
        self.tail.prev=self.head
    def _rem(self,node):
        prev=node.prev
        nex=node.next
        prev.next=nex
        nex.prev=prev
    def _firs(self,node):
        first=self.head.next
        self.head.next=node
        node.prev=self.head
        node.next=first
        first.prev=node
    def get(self, key):
        """
        :type key: int
        :rtype: int
        """
        if key not in self.dic:
            return -1
        node=self.dic.get(key)
        self._rem(node)
        self._firs(node)
        return node.value
    def put(self, key, value):
        """
        :type key: int
        :type value: int
        :rtype: None
        """
        if key in self.dic:
            node=self.dic[key]
            node.value=value
            self._rem(node)
            self._firs(node)
            return
        nnode=Node(key,value)
        self.dic[key]=nnode
        self._firs(nnode)
        if len(self.dic)>self.capacity:
            ll=self.tail.prev
            self._rem(ll)
            del self.dic[ll.key]
        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
