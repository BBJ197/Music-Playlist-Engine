from SingleLinkedList import SingeleLinkedList
from DoublelinkedList import DoublelinkedList
from CircularLinkedList import CircularLinkedList


# single linked  list test

Single = SingeleLinkedList()

Single.add_song([1,'s','d', 'l', 1])
Single.add_song([2,'t','g', 'l', 2])
Single.add_song([3,'r','h', 'l', 2])
Single.add_song([4,'y','f', 'l', 2])
Single.add_song([4,'y','f', 'l', 2])
Single.add_song([5,'y','f', 'l', 2])
assert len(Single) == 5

Single.insert_song(3, [6,'q','h', 'l', 2])
assert len(Single) == 6

Single.total_duration()

Single.remove_song(5)
assert len(Single) == 5

assert Single.current_song()[0] == 1

assert Single.next_song()[0] == 2

print("=== Single Linked Test passed! ===")


# double linked  list test

Double = DoublelinkedList()

Double.add_song([1,'s','d', 'l', 1])
Double.add_song([2,'t','g', 'l', 2])
Double.add_song([3,'r','h', 'l', 2])
Double.add_song([4,'y','f', 'l', 2])
Double.add_song([4,'y','f', 'l', 2])
Double.add_song([5,'y','f', 'l', 2])
assert len(Double) == 5

Double.insert_song(3, [6,'q','h', 'l', 2])
assert len(Double) == 6

Double.total_duration()

Double.remove_song(5)
assert len(Double) == 5

assert Double.current_song()[0] == 1

assert Double.next_song()[0] == 2

assert Double.previous_song()[0] == 1

print("==== Double Linked List Test passed! ====")


# circular linked  list test

Circular = CircularLinkedList()

Circular.add_song([1,'s','d', 'l', 1])
Circular.add_song([2, 'd', 'b', 'n', 2])
Circular.add_song([3,'r','h', 'l', 2])
Circular.add_song([4,'y','f', 'l', 2])
Circular.add_song([4,'y','f', 'l', 2])
Circular.add_song([5,'y','f', 'l', 2])
assert len(Circular) == 5

Circular.insert_song(3, [6,'q','h', 'l', 2])
assert len(Circular) == 6

Circular.total_duration()

Circular.remove_song(5)
assert len(Circular) == 5

assert Circular.current_song()[0] == 1

assert Circular.next_song()[0] == 2
Circular.next_song()
Circular.next_song()
Circular.next_song()
Circular.next_song()
assert Circular.next_song()[0] == 2

print("===== Circular Linked List Test passed! ====")
print("All tests have passed")