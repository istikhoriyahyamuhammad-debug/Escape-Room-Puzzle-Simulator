class WinCondition:
    """Kondisi menang. Password pintu keluar dicek lewat Graph."""

    def __init__(self, rumah):
        self.rumah = rumah
        self.menang = False

    # Memeriksa password pintu keluar (alasan gagal dicetak oleh Graph)
    def cek_password(self, password):

        if not self.rumah.can_enter("Keluar", password=password):
            return False

        print("\n==============================")
        print("SELAMAT! KAMU BERHASIL KELUAR!")
        print("==============================")

        self.menang = True
        return True

    # Memeriksa status kemenangan
    def cek_kemenangan(self):
        return self.menang


# ===================================
# PENGUJIAN WIN CONDITION
# ===================================

if __name__ == "__main__":

    # Jalankan dari folder utama: python -m services.win_condition
    from services.project_service import rumah

    game = WinCondition(rumah)

    print("===== ESCAPE ROOM SIMULATOR =====")

    # Meminta input password dari pemain
    password = input("\nMasukkan password pintu keluar: ")
    game.cek_password(password)

    # Menampilkan status permainan
    if game.cek_kemenangan():
        print("Status: MENANG")
    else:
        print("Status: BELUM MENANG")
