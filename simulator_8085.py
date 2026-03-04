class Intel8085:
    def __init__(self):
        self.memory=[0]*65536
        self.reset()

    def reset(self):
        self.A=0
        self.B=0
        self.C=0
        self.D=0
        self.E=0
        self.H=0
        self.L=0
        self.PC=0
        self.SP=0xFFFF
        self.flags={'CY':0,'P':0,'AC':0,'Z':0,'S':0}

    def write_memory(self,address,value):
        self.memory[address]=value & 0xFF

    def read_memory(self,address):
        return self.memory[address]

    def update_flags(self,result,operand1=0,operand2=0):
        clipped=result & 0xFF
        self.flags['Z']=1 if clipped==0 else 0
        self.flags['S']=1 if (clipped & 0x80) else 0
        self.flags['P']=1 if bin(clipped).count('1')%2==0 else 0
        self.flags['CY']=1 if (result>0xFF or result<0) else 0
        self.flags['AC']=1 if ((operand1 & 0x0F)+(operand2 & 0x0F))>0x0F else 0

    def fetch(self):
        byte=self.read_memory(self.PC)
        self.PC+=1
        return byte

    def execute(self,opcode):
        if opcode==0x3A:
            low=self.fetch(); high=self.fetch()
            self.A=self.memory[(high<<8)|low]
        elif opcode==0x76:
            return False
        elif opcode==0x32:
            low=self.fetch(); high=self.fetch()
            self.memory[(high<<8)|low]=self.A
        elif opcode==0x3E:
            self.A=self.fetch()
        elif opcode==0x06:
            self.B=self.fetch()
        elif opcode==0x47:
            self.B=self.A
        elif opcode==0x4F:
            self.C=self.A
        elif opcode==0x57:
            self.D=self.A
        elif opcode==0x80:
            result=self.A+self.B
            self.update_flags(result,self.A,self.B)
            self.A=result & 0xFF
        elif opcode==0x82:
            result=self.A+self.D
            self.update_flags(result,self.A,self.D)
            self.A=result & 0xFF
        elif opcode==0x04:
            self.B=(self.B+1) & 0xFF
        elif opcode==0x05:
            self.B=(self.B-1) & 0xFF
        elif opcode==0x0D:
            result=(self.C-1) & 0xFF
            self.update_flags(result)
            self.C=result
        elif opcode==0xC2:
            low=self.fetch(); high=self.fetch()
            if self.flags['Z']==0:
                self.PC=(high<<8)|low
        elif opcode==0xCA:
            low=self.fetch(); high=self.fetch()
            if self.flags['Z']==1:
                self.PC=(high<<8)|low
        elif opcode==0xFA:
            low=self.fetch(); high=self.fetch()
            if self.flags['S']==1:
                self.PC=(high<<8)|low
        elif opcode==0xC3:
            low=self.fetch(); high=self.fetch()
            self.PC=(high<<8)|low
        elif opcode==0xE6:
            value=self.fetch()
            result=self.A & value
            self.update_flags(result,self.A,value)
            self.A=result
        elif opcode == 0x5F:  # MOV E,A
            self.E = self.A

        elif opcode == 0x7B:  # MOV A,E
            self.A = self.E

        return True

    def run(self,start_address):
        self.PC=start_address
        running=True
        while running:
            opcode=self.fetch()
            running=self.execute(opcode)
# patch: add MOV E,A and MOV A,E