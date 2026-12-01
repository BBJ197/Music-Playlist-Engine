class node:
    def __init__(self, data):
        self.data=data
        self.next=None
        self.prev = None

class DoublelinkedList:
    def __init__(self):
        self.head = None
        self.current = None

    def __len__(self):
        count = 0

        if self.head is None:
            return count
        
        curr = self.head

        while curr is not None:
            count+=1
            curr = curr.next
        return count
    
    def song_validation(self, song):
        if len(song) != 5:
            return "missing meta data"
        
        if type(song[0]) is not int or song[0] < 0:
            return "id must be a posetive intiger" 
        
        if type(song[-1]) is not int or song[-1] <= 0:
            return "duration should be psetive number"
        
        curr = self.head

        while curr is not None:
            if curr.data[0] == song[0]:
                return "duplicate Id"
            curr = curr.next
        return None

    def display_playlist(self):
        if self.head is None:
            return
        
        curr = self.head

        print ("none <=>", end=" ")
        while curr is not None:
            print(f"{curr.data} <=>", end = " ")
            curr = curr.next
        print("none")

    def add_song(self, song):
        if (self.song_validation(song) is None):

            if self.head is None:
                self.head = node(song)
                self.current = self.head
                return
            
            curr = self.head

            while curr.next is not None:
                curr = curr.next
            
            curr.next = node(song)
            curr.next.prev = curr 
        else:
            print (self.song_validation(song))
    
    def insert_song(self, position, song):
        if (self.song_validation(song) is None):
            if position<0 or position > len(self):
                return "out of bound"
            
            if position == len(self):
                return self.add_song(song)

            newNode = node(song)

            if position == 0:
                newNode.next = self.head
                self.head = newNode
                self.head.next.prev = self.head
                return
            
            curr = self.head

            for i in range (position - 1):
                curr = curr.next
            newNode.next = curr.next
            curr.next = newNode
            curr.next.prev = curr
            curr.next.next.prev = curr.next
        
        else:
            return self.song_validation(song)
    
    def remove_song(self, song_id):
        if self.head is None:
            return "Its already empty"
        
        if self.head.data[0] == song_id:
            if self.head is self.current:
                self.current = self.head.next
            self.head = self.head.next
            if self.head is not None:
                self.head.prev = None            
            return
        
        curr = self.head
        while curr.next is not None:
            if curr.next.data[0] == song_id:
                if curr.next is self.current:
                    self.current = curr.next.next
                curr.next = curr.next.next
                if curr.next is not None:
                    curr.next.prev = curr
                return
            curr = curr.next
        return "song not found"
    
    def search_song(self, title):
        if self.head is None:
            return "Playlist is empty"
            
        results = []
        curr = self.head
        while curr is not None:
            if curr.data[1].lower() == title.lower():
                results.append(curr.data)
            curr = curr.next
        
        if len(results) == 0:
            return("Song hv NOT been found")
        return(f"Songs hv been found {results}")
    
    def total_duration(self):
        duration = 0
        curr = self.head
        while curr is not None:
            duration += curr.data[-1]
            curr = curr.next
        print (duration)

    def reverse_playlist(self):
        if self.head is None or self.head.next is None:
            return "cant reverse it"
        
        curr = self.head

        while curr is not None:
            nextNode = curr.next
            curr.next = curr.prev
            curr.prev = nextNode
            lastCurr = curr
            curr = nextNode
        
        self.head = lastCurr
    
    def current_song(self):
        if self.current is None:
            return None
        
        return self.current.data
    
    def next_song(self):
        if self.current is None:
            return "playlist empty"
        
        if self.current.next is None:
            return "ur on the last song"

        self.current = self.current.next
        return self.current.data
    
    def previous_song(self):
        if self.current is None:
            return "playlist empty"
        
        if self.current.prev is None:
            return "ur on the first song"
        
        self.current = self.current.prev
        return self.current.data
        