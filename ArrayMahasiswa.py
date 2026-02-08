class Mahasiswa:
    def __init__(self):
        self.capacity = 10
        self.ArrayMahasiswa = [[None, None] for _ in range(self.capacity)]
        self.count = 0

    def show_ArrayMahasiswa(self):
        if self.count == 0:
            print("\n[!] Array Kosong.")
        else:
            print("\n--- Data Mahasiswa ---")
            for i in range(self.count):
                print(f"{i+1}. {self.ArrayMahasiswa[i][0]} - {self.ArrayMahasiswa[i][1]}")

    def insert_at_pos(self, pos, nim, nama):
        if self.count >= self.capacity:
            print("[!] Array Penuh!")
            return
        
        # Geser data ke kanan dari posisi target
        for i in range(self.count, pos, -1):
            self.ArrayMahasiswa[i] = self.ArrayMahasiswa[i-1]
        
        self.ArrayMahasiswa[pos] = [nim, nama]
        self.count += 1

    def delete_at_pos(self, pos):
        if self.count == 0:
            print("[!] Array Kosong!")
            return
        
        # Geser data ke kiri menimpa data yang dihapus
        for i in range(pos, self.count - 1):
            self.ArrayMahasiswa[i] = self.ArrayMahasiswa[i+1]
        
        self.ArrayMahasiswa[self.count - 1] = [None, None]
        self.count -= 1

def main():
    mhs = Mahasiswa()
    while True:
        print("\n=== MENU ARRAY MAHASISWA ===")
        print("1. Insert at Beginning\n2. Insert at Position\n3. Insert at End")
        print("4. Delete from Beginning\n5. Delete Position\n6. Delete from End")
        print("7. Delete First Occurrence (by NIM)\n8. Show Data\n9. Exit")
        choice = input("Pilih menu: ")

        if choice in ['1', '2', '3']:
            nim = input("Masukkan NIM: ")
            nama = input("Masukkan Nama: ")
            if choice == '1': mhs.insert_at_pos(0, nim, nama)
            elif choice == '3': mhs.insert_at_pos(mhs.count, nim, nama)
            else:
                p = int(input(f"Posisi (1-{mhs.count+1}): ")) - 1
                if 0 <= p <= mhs.count: mhs.insert_at_pos(p, nim, nama)
                else: print("Posisi tidak valid!")

        elif choice == '4': mhs.delete_at_pos(0)
        elif choice == '6': mhs.delete_at_pos(mhs.count - 1)
        elif choice == '5':
            p = int(input(f"Posisi (1-{mhs.count}): ")) - 1
            if 0 <= p < mhs.count: mhs.delete_at_pos(p)
            else: print("Posisi tidak valid!")
        
        elif choice == '7':
            target = input("Masukkan NIM yang ingin dihapus: ")
            found = False
            for i in range(mhs.count):
                if mhs.data[i][0] == target:
                    mhs.delete_at_pos(i)
                    found = True
                    break
            if not found: print("Data tidak ditemukan.")

        elif choice == '8': mhs.show_ArrayMahasiswa()
        elif choice == '9': break

if __name__ == "__main__":

    main()
