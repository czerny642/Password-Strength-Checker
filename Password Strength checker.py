import re

def check_password_strength(password):
    """
    Cek kekuatan password berdasarkan kriteria dasar:
    - Minimal 8 karakter
    - Minimal 1 huruf besar
    - Minimal 1 huruf kecil
    - Minimal 1 angka
    - Minimal 1 simbol (!@#$%^&* atau lainnya)
    """
    score = 0
    feedback = []

    # Cek panjang password
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password harus minimal 8 karakter.")

    # Check capital letters
    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("Tambahkan setidaknya satu huruf kapital (A-Z).")

    # Check lowercase letters
    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("Tambahkan setidaknya satu huruf kecil (a-z).")

    # Check the numbers
    if re.search(r'[0-9]', password):
        score += 1
    else:
        feedback.append("Tambahkan setidaknya satu angka (0-9).")

    # Check symbols
    if re.search(r'[!@#$%^&*()_+\-=\[\]{};:"\\|,.<>\/?]', password):
        score += 1
    else:
        feedback.append("Tambahkan setidaknya satu simbol (!@#$%^&*, dst).")

    # Determine the password strength level
    if score == 5:
        strength = "🔥 Sangat Kuat! (Sangat Rekomendasi)"
    elif score >= 3:
        strength = "✅ Kuat"
    elif score >= 2:
        strength = "⚠️ Cukup – Harus diperbaiki"
    else:
        strength = "❌ Lemah – Jangan digunakan!"

    # Show results
    print("\n📋 Hasil Analisis Keamanan Password:")
    print(f"  🔐 Password: {password}")
    print(f"  📊 Skor: {score}/5")
    print(f"  🛡️  Level: {strength}")

    if feedback:
        print("\n💡 Saran Perbaikan:")
        for item in feedback:
            print(f"  - {item}")

# Run function
if __name__ == "__main__":
    user_password = input("Masukkan password yang ingin diperiksa: ")
    check_password_strength(user_password)
