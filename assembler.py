class Program:
    def __init__(self,start=0x1000):
        self.start=start
        self.current=start
        self.bytes=[]

    def emit(self,*bytes_):
        for b in bytes_:
            self.bytes.append(b)
            self.current+=1

    def here(self):
        return self.current

    def load(self,cpu):
        for i,byte in enumerate(self.bytes):
            cpu.write_memory(self.start+i,byte)