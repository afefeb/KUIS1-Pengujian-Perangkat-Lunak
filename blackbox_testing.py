TESTER = "Tester: Akwila Febryan Santoso - 235150201111057"
# FR-01: Validasi Durasi Pinjam (1–4 jam)

def validate_duration(duration):
    if 1 <= duration <= 4:
        return "DITERIMA: Sistem menerima peminjaman"
    else:
        return "DITOLAK: Sistem menolak peminjaman"

print("=====Tugas 1: EP & BVA=====")
print(TESTER)
# TEST CASE EP
print("=== TEST CASE EP ===")
print("TC_EP_01 (3):", validate_duration(3))  
print("TC_EP_02 (0):", validate_duration(0))  
print("TC_EP_03 (6):", validate_duration(6)) 

# TEST CASE BVA
print("\n=== TEST CASE BVA ===")
print("TC_BVA_01 (0):", validate_duration(0))  
print("TC_BVA_02 (1):", validate_duration(1))  
print("TC_BVA_03 (2):", validate_duration(2))  
print("TC_BVA_04 (3):", validate_duration(3))  
print("TC_BVA_05 (4):", validate_duration(4))  
print("TC_BVA_06 (5):", validate_duration(5))  

# FR-02: Aturan Peminjaman Ruang

def can_book(registered, violation, room_available):
    # DT-02: Tidak terdaftar → langsung gagal
    if not registered:
        return "E2: Gagal (Tidak Terdaftar)"

    # DT-03: Terdaftar tapi punya pelanggaran
    if violation:
        return "E3: Gagal (Pelanggaran)"

    # DT-04: Terdaftar, tidak ada pelanggaran tapi ruang tidak tersedia
    if not room_available:
        return "E4: Gagal (Tidak Tersedia)"

    # DT-01: semua kondisi terpenuhi
    return "E1: Berhasil"

print("\n=====Tugas 2: Decision Table=====")
print(TESTER)
# TEST CASE DECISION TABLE
print("=== TEST CASE DECISION TABLE ===")
print("DT-01 (T, F, T):", can_book(True, False, True))     
print("DT-02 (F, -, -):", can_book(False, False, True))    
print("DT-03 (T, T, -):", can_book(True, True, True))      
print("DT-04 (T, F, F):", can_book(True, False, False))    

# FR-03: State Transition Sistem Peminjaman Ruang
class Room:
    def __init__(self):
        self.state = "AVAILABLE"

    def book(self):
        if self.state == "AVAILABLE":
            self.state = "RESERVED"
            return "Valid: RESERVED"
        return "Ditolak"

    def check_in(self):
        if self.state == "RESERVED":
            self.state = "OCCUPIED"
            return "Valid: OCCUPIED"
        return "Ditolak"

    def check_out(self):
        if self.state == "OCCUPIED":
            self.state = "AVAILABLE"
            return "Valid: AVAILABLE"
        return "Ditolak"

    def cancel(self):
        if self.state == "RESERVED":
            self.state = "AVAILABLE"
            return "Valid: AVAILABLE"
        return "Ditolak"

room = Room()
print("\n=====Tugas 3: State Transition=====")
print(TESTER)
# TEST CASE VALID
print("=== VALID TRANSITION ===")
print("TC_ST_01:", room.book())        
print("TC_ST_02:", room.check_in())    
print("TC_ST_03:", room.check_out())   
room.state = "RESERVED"
print("TC_ST_04:", room.cancel())     


# TEST CASE INVALID
print("\n=== INVALID TRANSITION ===")
# AVAILABLE state
room = Room()

print("TC_ST_05:", room.check_in())    
print("TC_ST_06:", room.check_out())   

# RESERVED state
room.state = "RESERVED"
print("TC_ST_07:", room.book())       
print("TC_ST_08:", room.check_out())  

# OCCUPIED state
room.state = "OCCUPIED"
print("TC_ST_09:", room.book())        
print("TC_ST_10:", room.check_in())    
print("TC_ST_11:", room.cancel())     
# AVAILABLE state
room = Room()
print("TC_ST_12:", room.cancel())      
