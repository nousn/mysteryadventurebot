import time
import random

def typing_effect(text, delay=0.05):
    """Efek teks seperti sedang diketik"""
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def gacha_hp():
    """Sistem gacha untuk mendapatkan HP dan random"""
    hp_options = [2000, 4500, 10000]
    return random.choice(hp_options)

def display_stats(hp, attack, defense, crit_rate, crit_damage):
    """Menampilkan stat pemain dengan typing effect"""
    print("\n" + "="*50)
    typing_effect("⚔️  BASIC STAT PEMAIN ⚔️", delay=0.05)
    print("="*50)
    time.sleep(0.3)
    typing_effect(f"❤️  HP: {hp}", delay=0.05)
    time.sleep(0.2)
    typing_effect(f"⚡ ATTACK: {attack}", delay=0.05)
    time.sleep(0.2)
    typing_effect(f"🛡️  DEFENSE: {defense}", delay=0.05)
    time.sleep(0.2)
    typing_effect(f"💥 CRIT RATE: {crit_rate}%", delay=0.05)
    time.sleep(0.2)
    typing_effect(f"🔥 CRIT DAMAGE: {crit_damage}%", delay=0.05)
    print("="*50 + "\n")

def display_skill_bonus(skill_name):
    """Menampilkan bonus stat dari skill"""
    bonus_stats = {
        "skill1": {"hp": 2000, "attack": 100, "defense": 200, "crit_rate": 10, "crit_damage": 20},
        "skill2": {"hp": 2000, "attack": 100, "defense": 200, "crit_rate": 10, "crit_damage": 20}
    }
    
    if skill_name in bonus_stats:
        stats = bonus_stats[skill_name]
        print("\n✨ Bonus Stat dari skill:")
        print(f"  ❤️  +{stats['hp']} HP")
        print(f"  ⚡ +{stats['attack']} ATTACK")
        print(f"  🛡️  +{stats['defense']} DEFENSE")
        print(f"  💥 +{stats['crit_rate']}% CRIT RATE")
        print(f"  🔥 +{stats['crit_damage']}% CRIT DAMAGE\n")

def intro_gunung_emas(nama):
    """Story intro untuk Gunung Emas - Dark Fantasy"""
    print("\n" + "="*60)
    typing_effect("🏔️  DARK FANTASY - PUNCAK GUNUNG EMAS 🏔️", delay=0.05)
    print("="*60 + "\n")
    
    time.sleep(1)
    typing_effect(f"Sudah bertahun-tahun... sudah bertahun-tahun sejak hari itu...", delay=0.04)
    time.sleep(1)
    typing_effect(f"{nama.upper()}, nama itu masih terngiang di telingamu.", delay=0.04)
    time.sleep(1)
    typing_effect(f"Saudara kembarmu... {nama.upper()}, yang terakhir kali terlihat saat pertarungan sengit.", delay=0.04)
    time.sleep(1)
    typing_effect(f"Monster jahat itu... monster yang merenggut masa depanmu, merenggut dirinya darimu.", delay=0.04)
    time.sleep(1)
    typing_effect(f"Kau sudah merasakan kehilangan, tapi ada secercah harapan...", delay=0.04)
    time.sleep(1)
    typing_effect(f"Katanya, para korban monster itu dikurung di Puncak Gunung Emas, di sarangnya.", delay=0.04)
    time.sleep(1)
    typing_effect(f"Kau akan pergi ke sana. Kau HARUS pergi ke sana. Untuk membawanya pulang.", delay=0.04)
    time.sleep(1)
    typing_effect(f"Langit gelap menghampiri. Badai gelap menyertai perjalananmu menuju Puncak yang terkutuk itu.", delay=0.04)
    time.sleep(2)
    print("\n" + "="*60 + "\n")

def intro_pantai_mutiara(nama):
    """Story intro untuk Pantai Mutiara - Mystery/Discovery"""
    print("\n" + "="*60)
    typing_effect("🏖️  MYSTERY OF LOST MEMORIES - PANTAI MUTIARA 🏖️", delay=0.05)
    print("="*60 + "\n")
    
    time.sleep(1)
    typing_effect(f"Mata membuka perlahan... dunia terasa begitu asing.", delay=0.04)
    time.sleep(1)
    typing_effect(f"Pasir putih menyambutmu. Ombak laut berbisik namun tidak jelas.", delay=0.04)
    time.sleep(1)
    typing_effect(f"Siapa aku? Ke mana aku datang? Semuanya... kosong.", delay=0.04)
    time.sleep(1)
    typing_effect(f"Kau bernama {nama.upper()}, tapi itu adalah satu-satunya yang kau tahu.", delay=0.04)
    time.sleep(1)
    typing_effect(f"Tidur panjang telah membuatmu lupa segalanya. Semua kenangan seperti mimpi yang luntur.", delay=0.04)
    time.sleep(1)
    typing_effect(f"Namun... ada sesuatu dalam hatimu, ada perasaan yang mendesak...", delay=0.04)
    time.sleep(1)
    typing_effect(f"Perasaan bahwa kau sedang mencari seseorang. Seseorang yang sangat penting.", delay=0.04)
    time.sleep(1)
    typing_effect(f"Pantai Mutiara ini adalah awalnya. Dari sini, kau akan mengungkap misteri masa lalumu.", delay=0.04)
    time.sleep(1)
    typing_effect(f"Dari sini, kau akan kembali menemukan apa yang telah hilang.", delay=0.04)
    time.sleep(2)
    print("\n" + "="*60 + "\n")

def show_companion():
    """Menampilkan makhluk terbang imut yang membantu"""
    print("\n✨ " * 20)
    print("\n")
    typing_effect("Tiba-tiba, cahaya lembut muncul dari langit...", delay=0.05)
    time.sleep(1)
    print("""
         ╭─────────────────────╮
         │        ※(◕‿◕)※       │
         │   COMPANION IMUT    │
         │  Aku akan membantumu! │
         ╰─────────────────────╯
    """)
    time.sleep(1)
    typing_effect("Makhluk terbang imut itu mendekatimu dengan senyuman hangat.", delay=0.05)
    time.sleep(1)
    typing_effect("'Namaku Lumina! Aku akan menemanimu dalam petualangan ini dan membantumu menghadapi segala rintangan!'", delay=0.04)
    time.sleep(1)
    print("\n✨ " * 20)
    print()

def show_enemy():
    """Menampilkan visualisasi musuh"""
    print("\n" + "="*60)
    print("""
                    🐉 DARK BEAST 🐉
                      
                       /\_/\\
                      ( o.o )
                       > ^ <
                      /|   |\\
                     / |   | \\
                    
    """)
    print("="*60)
    print(f"👹 LEVEL: 50")
    print(f"❤️  HP: 2000")
    print("="*60)
    print()

def calculate_damage(stat_value, skill_type):
    """Hitung damage berdasarkan type serangan"""
    if skill_type == "basic":
        damage = stat_value + random.randint(50, 150)
    elif skill_type == "skill":
        damage = int(stat_value * 1.5) + random.randint(100, 200)
    elif skill_type == "ultimate":
        damage = int(stat_value * 2.5) + random.randint(200, 300)
    return damage

def battle_system(nama, player_hp, player_attack, player_defense, enemy_hp=2000):
    """Sistem pertarungan"""
    print("\n" + "="*60)
    typing_effect("⚔️  PERTARUNGAN DIMULAI! ⚔️", delay=0.05)
    print("="*60 + "\n")
    
    show_enemy()
    
    enemy_current_hp = enemy_hp
    player_current_hp = player_hp
    turn = 1
    
    while player_current_hp > 0 and enemy_current_hp > 0:
        print(f"\n--- PUTARAN {turn} ---")
        print(f"💪 {nama.upper()} HP: {player_current_hp} | 🐉 Enemy HP: {enemy_current_hp}")
        print("\n1. ⚔️  Basic Attack")
        print("2. 🔥 Skill")
        print("3. ⚡ Ultimate")
        
        while True:
            action = input("\nPilih aksi (1/2/3): ")
            if action in ["1", "2", "3"]:
                break
            print("❌ Pilihan tidak valid!")
        
        # Player menyerang
        if action == "1":
            action_name = "Basic Attack"
            damage = calculate_damage(player_attack, "basic")
        elif action == "2":
            action_name = "Skill"
            damage = calculate_damage(player_attack, "skill")
        else:
            action_name = "Ultimate"
            damage = calculate_damage(player_attack, "ultimate")
        
        typing_effect(f"\n🗡️  {nama.upper()} menggunakan {action_name}!", delay=0.05)
        time.sleep(0.5)
        typing_effect(f"💥 Damage: {damage}", delay=0.05)
        enemy_current_hp -= damage
        
        time.sleep(1)
        
        if enemy_current_hp <= 0:
            print(f"\n🐉 Enemy HP: 0 (Defeated!)")
            print("\n" + "="*60)
            typing_effect("🎉 KEMENANGAN! 🎉", delay=0.05)
            typing_effect(f"Musuh telah dikalahkan! {nama} melanjutkan petualangannya...", delay=0.04)
            print("="*60 + "\n")
            break
        
        # Enemy menyerang balik
        time.sleep(1)
        enemy_damage = random.randint(100, 300)
        actual_damage = max(1, enemy_damage - int(player_defense * 0.1))
        
        typing_effect(f"\n🐉 Musuh membalas dengan serangan ganas!", delay=0.05)
        time.sleep(0.5)
        typing_effect(f"💥 Damage: {actual_damage}", delay=0.05)
        player_current_hp -= actual_damage
        
        time.sleep(1)
        
        if player_current_hp <= 0:
            print(f"\n💪 {nama.upper()} HP: 0 (Defeated!)")
            print("\n" + "="*60)
            typing_effect("💀 KEKALAHAN... 💀", delay=0.05)
            typing_effect(f"Petualangan {nama} berakhir di sini...", delay=0.04)
            print("="*60 + "\n")
            break
        
        print(f"\n💪 {nama.upper()} HP: {player_current_hp} | 🐉 Enemy HP: {enemy_current_hp}")
        turn += 1
        time.sleep(2)

def game_utama():
    print("--- MEMULAI PETUALANGAN DIGITAL ---")
    nama = input("Petualang siapa kah kamu? = ")
    
    # Efek sparkling welcome message
    print(f"\n🌟 WELCOME TO MY WORLD, {nama.upper()}! 🌟\n")
    
    # Jeda 1 detik dengan efek typing
    time.sleep(1)
    typing_effect("Pilih petualanganmu...", delay=0.05)
    
    # Menu pilihan lokasi
    print("\n1. 🏔️  Puncak Gunung Emas")
    print("2. 🏖️  Pantai Mutiara")
    
    while True:
        pilihan = input("\nPilih (1/2): ")
        if pilihan in ["1", "2"]:
            break
        print("❌ Pilihan tidak valid! Silakan pilih 1 atau 2.")
    
    # Sistem gacha HP
    hp_gacha = gacha_hp()
    print(f"\n✨ Spinner gacha berputar...\n")
    time.sleep(2)
    
    typing_effect(f"🎉 Selamat! Kamu mendapatkan HP: {hp_gacha}\n", delay=0.1)
    
    lokasi = "Puncak Gunung Emas" if pilihan == "1" else "Pantai Mutiara"
    print(f"📍 Kamu akan pergi ke: {lokasi}\n")
    
    # Basic stat pemain
    base_hp = 3000 + hp_gacha
    base_attack = 500
    base_defense = 600
    base_crit_rate = 10
    base_crit_damage = 80
    
    # Tampilkan basic stat
    time.sleep(1)
    display_stats(base_hp, base_attack, base_defense, base_crit_rate, base_crit_damage)
    
    # Pilihan skill utama
    print("\n🎯 Pilih 1 SKILL UTAMA untuk ditambahkan ke stat:\n")
    print("1. ⚔️  SKILL SLASH FATAL")
    print("   Serangan cepat dengan damage tinggi")
    display_skill_bonus("skill1")
    
    print("2. 🌪️  SKILL TORNADO VORTEX")
    print("   Serangan memutar dengan area damage")
    display_skill_bonus("skill2")
    
    while True:
        skill_choice = input("Pilih skill (1/2): ")
        if skill_choice in ["1", "2"]:
            break
        print("❌ Pilihan tidak valid! Silakan pilih 1 atau 2.")
    
    # Tambahkan bonus skill ke stat
    skill_name = "Slash Fatal" if skill_choice == "1" else "Tornado Vortex"
    skill_bonus_hp = 2000
    skill_bonus_attack = 100
    skill_bonus_defense = 200
    skill_bonus_crit_rate = 10
    skill_bonus_crit_damage = 20
    
    # Hitung final stat
    final_hp = base_hp + skill_bonus_hp
    final_attack = base_attack + skill_bonus_attack
    final_defense = base_defense + skill_bonus_defense
    final_crit_rate = base_crit_rate + skill_bonus_crit_rate
    final_crit_damage = base_crit_damage + skill_bonus_crit_damage
    
    # Tampilkan stat setelah skill dipilih
    print(f"\n✅ Skill {skill_name} dipilih! Stat diperbarui:")
    time.sleep(1)
    display_stats(final_hp, final_attack, final_defense, final_crit_rate, final_crit_damage)
    
    # Menu masuk story atau menunggu
    print("\n" + "="*50)
    typing_effect("Apakah kamu siap untuk memulai petualanganmu?", delay=0.05)
    print("="*50)
    print("\n1. 📖 Masuki Cerita")
    print("2. ⏳ Tunggu Sebentar")
    
    while True:
        story_choice = input("\nPilih (1/2): ")
        if story_choice in ["1", "2"]:
            break
        print("❌ Pilihan tidak valid! Silakan pilih 1 atau 2.")
    
    if story_choice == "2":
        typing_effect("Kamu sedang bersiap diri...", delay=0.05)
        time.sleep(2)
    
    # Tampilkan story sesuai lokasi
    if pilihan == "1":
        intro_gunung_emas(nama)
    else:
        intro_pantai_mutiara(nama)
    
    # Tampilkan companion
    show_companion()
    
    # Pilihan lanjut atau tunggu
    print("="*50)
    typing_effect("Apakah kamu siap untuk melanjutkan?", delay=0.05)
    print("="*50)
    print("\n1. ▶️  Lanjut Petualangan")
    print("2. ⏳ Tunggu Sebentar")
    
    while True:
        continue_choice = input("\nPilih (1/2): ")
        if continue_choice in ["1", "2"]:
            break
        print("❌ Pilihan tidak valid! Silakan pilih 1 atau 2.")
    
    if continue_choice == "2":
        typing_effect("Kamu berbincang dengan Lumina, mempersiapkan diri untuk membaca masa depan...", delay=0.04)
        time.sleep(2)
    
    # Encounter dengan musuh
    print("\n" + "="*50)
    typing_effect("Tiba-tiba, suara gemuruh terdengar dari kejauhan...", delay=0.05)
    time.sleep(1)
    typing_effect("Sebuah makhluk gelap muncul dari balik kabut!", delay=0.05)
    time.sleep(1)
    typing_effect("'Lumina! Bersiaplah!'", delay=0.05)
    print("="*50 + "\n")
    time.sleep(2)
    
    # Mulai pertarungan
    battle_system(nama, final_hp, final_attack, final_defense)
    
    # Silahkan lanjutkan alur ceritamu di bawah ini menggunakan AI
    
if __name__ == "__main__":
    game_utama()