def hitung_rata_rata():
    print("\n=== Hitung Nilai Rata-Rata ===")
    n = int(input("Berapa banyak nilai? "))
    total = 0
    for i in range(n):
        nilai = float(input(f"Masukkan nilai ke-{i+1}: "))
        total += nilai
    print(f"Rata-rata nilai = {total/n:.2f}")

def konversi_suhu():
    print("\n=== Konversi Suhu ===")
    print("1. Celcius → Fahrenheit")
    print("2. Fahrenheit → Celcius")
    print("3. Celcius → Kelvin")
    print("4. Kelvin → Celcius")
    print("5. Fahrenheit → Kelvin")
    print("6. Kelvin → Fahrenheit")
    pilih = input("Pilih (1 until 6): ")
    if pilih == "1":
        c = float(input("Masukkan suhu dalam Celcius: "))
        f = (c * 9/5) + 32
        print(f"Hasil: {f:.2f} °F")
    elif pilih == "2":
        f = float(input("Masukkan suhu dalam Fahrenheit: "))
        c = (f - 32) * 5/9
        print(f"Hasil: {c:.2f} °C")
    elif pilih == "3": 
        f = float(input("Masukkan suhu dalam Celcius: "))
        c = f + 273.15
        print(f"Hasil: {c:.2f} °K")
    elif pilih == "4":
        f = float(input("Masukkan suhu dalam Kelvin: "))
        c = f - 273.15
        print(f"Hasil: {c:.2f} °C")
    elif pilih == "5":
        f = float(input("Masukkan suhu dalam Fahrenheit: "))
        c = (f - 32) * 5/9 + 273.15
        print(f"Hasil: {c:.2f} °K")
    elif pilih == "6":
        f = float(input("Masukkan suhu dalam Kelvin: "))
        c = (f - 273.15) * 9/5 + 32
        print(f"Hasil: {c:.2f} °F")
    else:
        print("Pilihan tidak valid.")

def fisika_jarak_waktu_kecepatan():
    print("\n=== Fisika: Jarak, Waktu, Kecepatan ===")
    print("1. Hitung Jarak (s = v × t)")
    print("2. Hitung Waktu (t = s ÷ v)")
    print("3. Hitung Kecepatan (v = s ÷ t)")
    pilih = input("Pilih (1/2/3): ")

    if pilih == "1":
        v = float(input("Masukkan kecepatan (m/s): "))
        t = float(input("Masukkan waktu (s): "))
        print(f"Jarak = {v * t} meter")
    elif pilih == "2":
        s = float(input("Masukkan jarak (m): "))
        v = float(input("Masukkan kecepatan (m/s): "))
        print(f"Waktu = {s / v} detik")
    elif pilih == "3":
        s = float(input("Masukkan jarak (m): "))
        t = float(input("Masukkan waktu (s): "))
        print(f"Kecepatan = {s / t} m/s")
    else:
        print("Pilihan tidak valid.")

def hitung_bmi():
    print("\n=== Hitung Indeks Massa Tubuh (BMI) ===")
    berat = float(input("Masukkan berat badan (kg): "))
    tinggi = float(input("Masukkan tinggi badan (cm): ")) / 100
    bmi = berat / (tinggi ** 2)
    print(f"BMI kamu = {bmi:.2f}")
    if bmi < 18.5:
        print("Status: Kurang berat badan")
    elif bmi < 25:
        print("Status: Normal")
    elif bmi < 30:
        print("Status: Kelebihan berat badan")
    else:
        print("Status: Obesitas")

def hitung_luas_bangun():
    print("\n=== Hitung Luas Bangun Datar ===")
    print("1. Persegi")
    print("2. Persegi Panjang")
    print("3. Segitiga")
    print("4. Lingkaran")
    pilih = input("Pilih (1/2/3/4): ")

    if pilih == "1":
        s = float(input("Masukkan sisi: "))
        print(f"Luas = {s*s}")
    elif pilih == "2":
        p = float(input("Masukkan panjang: "))
        l = float(input("Masukkan lebar: "))
        print(f"Luas = {p*l}")
    elif pilih == "3":
        a = float(input("Masukkan alas: "))
        t = float(input("Masukkan tinggi: "))
        print(f"Luas = {0.5*a*t}")
    elif pilih == "4":
        r = float(input("Masukkan jari-jari: "))
        print(f"Luas = {3.14159 * r**2:.2f}")
    else:
        print("Pilihan tidak valid.")

def main():
    while True:
        print("\n===== ASISTEN SEKOLAH PYTHON =====")
        print("1. Hitung Nilai Rata-Rata")
        print("2. Konversi Suhu")
        print("3. Fisika: Jarak, Waktu, Kecepatan")
        print("4. Hitung BMI (Indeks Massa Tubuh)")
        print("5. Hitung Luas Bangun Datar")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            hitung_rata_rata()
        elif pilihan == "2":
            konversi_suhu()
        elif pilihan == "3":
            fisika_jarak_waktu_kecepatan()
        elif pilihan == "4":
            hitung_bmi()
        elif pilihan == "5":
            hitung_luas_bangun()
        elif pilihan == "0":
            print("Terima kasih sudah menggunakan Asisten Sekolah!")
            break
        else:
            print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()
