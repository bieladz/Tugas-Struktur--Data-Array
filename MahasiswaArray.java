import java.util.Scanner;

public class MahasiswaArray {
    static String[][] data = new String[10][2];
    static int count = 0;
    static Scanner sc = new Scanner(System.in);
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        while (true) {
           System.out.println("MENU:");
            System.out.println("1. Insert Beginning");
            System.out.println("2. Insert Position");
            System.out.println("3. Insert End");
            System.out.println("4. Delete From Beginning");
            System.out.println("5. Delete Given Position");
            System.out.println("6. Delete From End");
            System.out.println("7. Delete First Occurrence");
            System.out.println("8. Show Data");
            System.out.println("9. Exit");
            System.out.print("Pilih menu (1-9): ");
            int choice = input.nextInt();

            if (choice == 9) break;

            switch (choice) {
                case 1: insert(0); break;
                case 2: 
                    System.out.print("Posisi: ");
                    insert(input.nextInt() - 1); 
                    break;
                case 3: insert(count); break;
                case 4: delete(0); break;
                case 5:
                    System.out.print("Posisi: ");
                    delete(input.nextInt() - 1);
                    break;
                case 6: delete(count - 1); break;
                case 7: deleteFirstOccurrence(); break;
                case 8: show(); break;
            }
        }
    }

    static void insert(int pos) {
        if (count >= 10 || pos < 0 || pos > count) {
            System.out.println("Gagal! Kapasitas penuh atau posisi salah.");
            return;
        }
        Scanner in = new Scanner(System.in);
        System.out.print("NIM: "); String nim = in.nextLine();
        System.out.print("Nama: "); String nama = in.nextLine();

        // Shifting right
        for (int i = count; i > pos; i--) {
            data[i][0] = data[i-1][0];
            data[i][1] = data[i-1][1];
        }
        data[pos][0] = nim;
        data[pos][1] = nama;
        count++;
    }

    static void delete(int pos) {
        if (count == 0 || pos < 0 || pos >= count) {
            System.out.println("Gagal! Data kosong atau posisi salah.");
            return;
        }
        // Shifting left
        for (int i = pos; i < count - 1; i++) {
            data[i][0] = data[i+1][0];
            data[i][1] = data[i+1][1];
        }
        count--;
    }

    static void deleteFirstOccurrence() {
        Scanner in = new Scanner(System.in);
        System.out.print("Cari NIM: "); String target = in.nextLine();
        for (int i = 0; i < count; i++) {
            if (data[i][0].equals(target)) {
                delete(i);
                return;
            }
        }
        System.out.println("Data tidak ditemukan.");
    }

    static void show() {
        for (int i = 0; i < count; i++) {
            System.out.println((i+1) + ". " + data[i][0] + " - " + data[i][1]);
        }
    }
}