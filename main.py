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

def gacha_item():
    """Sistem gacha untuk mendapatkan item setelah kemenangan"""
    items = {
        "heal": {"name": "🩹 Heal Potion", "value": 1000, "type": "heal"},
        "damage_bonus": {"name": "💥 Damage Boost", "value": 0.25, "type": "damage_bonus"},
        "attack_bonus": {"name": "⚡ Attack Boost", "value": 0.30, "type": "attack_bonus"}
    }
    item_key = random.choice(list(items.keys()))
    return items[item_key]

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
    print(r"""
                    🐉 DARK BEAST 🐉
                      
                       /\_/\
                      ( o.o )
                       > ^ <
                      /|   |\
                     / |   | \
                    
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

def apply_damage_buff(damage, buff_value):
    """Hitung damage dengan buff"""
    return int(damage * (1 + buff_value))

def battle_system(nama, player_hp, player_attack, player_defense, gacha_item=None, enemy_hp=2000):
    """Sistem pertarungan dengan dukungan gacha item"""
    print("\n" + "="*60)
    typing_effect("⚔️  PERTARUNGAN DIMULAI! ⚔️", delay=0.05)
    print("="*60 + "\n")
    
    show_enemy()
    
    enemy_current_hp = enemy_hp
    player_current_hp = player_hp
    turn = 1
    active_damage_buff = 0  # Buff damage untuk 1 turn
    active_attack_buff = 0  # Buff attack untuk 1 turn
    has_gacha_item = gacha_item is not None
    
    # Tampilkan item yang tersedia
    if has_gacha_item:
        print(f"\n🎁 Item tersedia: {gacha_item['name']}")
        if gacha_item['type'] == "heal":
            print(f"   Efek: Heal {gacha_item['value']} HP")
        elif gacha_item['type'] == "damage_bonus":
            print(f"   Efek: +{int(gacha_item['value']*100)}% damage untuk 1 turn")
        elif gacha_item['type'] == "attack_bonus":
            print(f"   Efek: +{int(gacha_item['value']*100)}% attack untuk 1 turn")
        print()
    
    while player_current_hp > 0 and enemy_current_hp > 0:
        print(f"\n--- PUTARAN {turn} ---")
        print(f"💪 {nama.upper()} HP: {player_current_hp} | 🐉 Enemy HP: {enemy_current_hp}")
        print("\n1. ⚔️  Basic Attack")
        print("2. 🔥 Skill")
        print("3. ⚡ Ultimate")
        if has_gacha_item:
            print(f"4. 🎁 {gacha_item['name']}")
        
        while True:
            action = input("\nPilih aksi (1/2/3" + ("/4" if has_gacha_item else "") + "): ")
            valid_choices = ["1", "2", "3"]
            if has_gacha_item:
                valid_choices.append("4")
            if action in valid_choices:
                break
            print("❌ Pilihan tidak valid!")
        
        # Reset buff setelah turn sebelumnya
        active_damage_buff = 0
        active_attack_buff = 0
        
        # Player menyerang
        if action == "1":
            action_name = "Basic Attack"
            damage = calculate_damage(player_attack, "basic")
        elif action == "2":
            action_name = "Skill"
            damage = calculate_damage(player_attack, "skill")
        elif action == "3":
            action_name = "Ultimate"
            damage = calculate_damage(player_attack, "ultimate")
        else:  # action == "4"
            # Gunakan gacha item
            item_type = gacha_item['type']
            if item_type == "heal":
                typing_effect(f"\n🩹 {nama.upper()} menggunakan {gacha_item['name']}!", delay=0.05)
                time.sleep(0.5)
                heal_amount = gacha_item['value']
                player_current_hp = min(player_current_hp + heal_amount, player_hp)
                typing_effect(f"✨ Pemulihan: +{heal_amount} HP", delay=0.05)
                typing_effect(f"💪 HP sekarang: {player_current_hp}", delay=0.05)
                has_gacha_item = False
            elif item_type == "damage_bonus":
                typing_effect(f"\n💥 {nama.upper()} menggunakan {gacha_item['name']}!", delay=0.05)
                time.sleep(0.5)
                typing_effect(f"⚡ Damage akan meningkat +{int(gacha_item['value']*100)}% untuk 1 turn!", delay=0.05)
                active_damage_buff = gacha_item['value']
                has_gacha_item = False
            else:  # attack_bonus
                typing_effect(f"\n⚡ {nama.upper()} menggunakan {gacha_item['name']}!", delay=0.05)
                time.sleep(0.5)
                typing_effect(f"💪 Attack akan meningkat +{int(gacha_item['value']*100)}% untuk 1 turn!", delay=0.05)
                active_attack_buff = gacha_item['value']
                has_gacha_item = False
            
            time.sleep(1)
            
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
            continue
        
        # Terapkan buff ke damage jika ada
        if active_damage_buff > 0:
            damage = apply_damage_buff(damage, active_damage_buff)
        
        # Terapkan buff attack jika ada
        if active_attack_buff > 0:
            player_attack_with_buff = int(player_attack * (1 + active_attack_buff))
            damage = calculate_damage(player_attack_with_buff, "basic" if action == "1" else "skill" if action == "2" else "ultimate")
        
        typing_effect(f"\n🗡️  {nama.upper()} menggunakan {action_name}!", delay=0.05)
        if active_damage_buff > 0:
            typing_effect(f"💥 Damage (dengan buff +{int(active_damage_buff*100)}%): {damage}", delay=0.05)
        else:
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

def story_after_victory(nama):
    """Story setelah kemenangan pertama - Lumina dan petualang berbincang"""
    print("\n" + "="*60)
    typing_effect("💫 PERJALANAN DILANJUTKAN 💫", delay=0.05)
    print("="*60 + "\n")
    
    time.sleep(1)
    typing_effect("Lumina terbang mengelilingi kepala mu dengan senang hati.", delay=0.04)
    time.sleep(1)
    print("\n'Kau hebat, hebat sekali!' ucap Lumina dengan antusias.")
    time.sleep(1.5)
    
    typing_effect(f"\nKau dan Lumina melanjutkan perjalanan sambil berjalan di tengah hutan yang tenang.", delay=0.04)
    time.sleep(1)
    
    print(f"\n'{nama.upper()}..., apa yang kau rasakan setelah menang tadi?'")
    time.sleep(1)
    
    typing_effect(f"\n{nama} terdiam sejenak, merenungkan pertarungan yang baru saja berlalu.", delay=0.04)
    time.sleep(1)
    
    print(f"\n'Aku... merasa takjub, Lumina. Kekuatan yang aku miliki... lebih dari yang aku kira.'")
    print("'Tapi juga... aku merasakan sesuatu, seperti ada bagian dari diriku yang menyadari semua ini.'")
    time.sleep(1.5)
    
    typing_effect("\nLumina mendekat dan melayang di hadapan wajahmu.", delay=0.04)
    time.sleep(1)
    
    print(f"\n'Aku ingin menceritakan sesuatu tentang diri ku', {nama.upper()}.'")
    print("'Aku bukan hanya sekadar makhluk penjaga biasa.'")
    time.sleep(1.5)
    
    typing_effect("\nLumina bersinar dengan cahaya yang lebih terang, matanya penuh kedalaman.", delay=0.04)
    time.sleep(1)
    
    print("\n'Aku adalah Lumina, pendamping yang dipilih oleh nasib untuk menemani Petualang sejati.'")
    print("'Selama ribuan tahun, aku telah menunggu dirimu untuk tiba.'")
    print("'Perasaanku terhadap mu... bukan hanya sebagai teman, tapi sesuatu yang lebih dalam.'")
    time.sleep(1.5)
    
    typing_effect(f"\n{nama} terkejut mendengar pengakuan Lumina.", delay=0.04)
    time.sleep(1)
    
    print(f"\n'Lumina... aku tidak tahu harus berkata apa. Tapi aku merasa koneksi aneh denganmu.'")
    print("'Setiap langkah bersamamu, aku merasa lebih... hidup.'")
    time.sleep(1.5)
    
    typing_effect("\nLumina tersenyum dengan hangat, cahayanya menembus kegelapan hutan.", delay=0.04)
    time.sleep(1)
    
    print(f"\n'Maka dari itu', {nama.upper()}, 'aku ingin membawamu ke suatu tempat yang istimewa.'")
    print("'Sebuah kota yang ramai dan penuh kehidupan, tempat di mana takdir kita mungkin akan terungkap.'")
    print("'Namanya... LIYUE. Pusat kota yang megah dan penuh warna.'")
    time.sleep(1.5)
    
    print(f"\n'Ayo, {nama.upper()}! Mari kita tuju Liyue bersama!'")
    
    print("\n" + "="*60 + "\n")
    time.sleep(2)

def story_liyue_arrival(nama):
    """Story kedatangan di kota Liyue"""
    print("\n" + "="*60)
    typing_effect("✨ TIBA DI KOTA LIYUE ✨", delay=0.05)
    print("="*60 + "\n")
    
    time.sleep(1)
    typing_effect("Kota Liyue membentang di hadapanmu dengan megah.", delay=0.04)
    time.sleep(1)
    
    typing_effect("Bangunan-bangunan tinggi dengan arsitektur yang indah menyamut mata.", delay=0.04)
    time.sleep(1)
    
    typing_effect("Aroma makanan lezat menyebar di setiap sudut jalan, membuat perutmu berbunyi.", delay=0.04)
    time.sleep(1)
    
    print(f"\n'Wow! Kota ini... sangat besar dan ramai!' kata {nama.upper()} dengan kagum.")
    time.sleep(1)
    
    typing_effect("\nKau dan Lumina berjalan melalui jalan-jalan sibuk kota, melihat berbagai pedagang dan pengunjung.", delay=0.04)
    time.sleep(1)
    
    print("\n'Ah! Aku mendengar ada seorang pedagang makanan yang sangat terkenal di sini.'")
    print("'Namanya Novian, dan dia membuat masakan yang paling enak di seluruh Liyue!'")
    print("'Mari kita temui dia!'")
    time.sleep(1.5)
    
    typing_effect("\nLumina membawamu ke sebuah warung makanan yang terlihat sangat nyaman dan ramai.", delay=0.04)
    time.sleep(1)
    
    print("""
    ╔════════════════════════════════╗
    ║   WARUNG MAKANAN NOVIAN        ║
    ║   🍜 CITA RASA AUTENTIK 🍜    ║
    ║   Makanan Terbaik di Liyue!     ║
    ╚════════════════════════════════╝
    """)
    
    time.sleep(1)
    typing_effect("Seorang pria ramah dengan senyum lebar menghampirimu dari dapur.", delay=0.04)
    time.sleep(1)
    
    print("\n'Selamat datang! Namaku Novian, pemilik warung ini!'")
    print("'Aku lihat ini pertama kalinya kalian berkunjung. Mari, duduk dan nikmati hidangan terbaik ku!'")
    time.sleep(1.5)
    
    print(f"\n'Terima kasih, Novian! Aku {nama.upper()}, dan ini Lumina, temanku yang setia.'")
    time.sleep(1.5)
    
    typing_effect("\nNovian mengambil kursi dan duduk santai berhadapan denganmu.", delay=0.04)
    time.sleep(1)
    
    print(f"\n'Jadi', {nama.upper()}, apa yang membawamu ke kota Liyue yang indah ini?'")
    print("'Kota ini selalu penuh dengan cerita dan petualangan yang menarik.'")
    time.sleep(1.5)
    
    print(f"\n'{nama.upper()} baru saja menyelesaikan sebuah pertarungan besar.'")
    print("'Kami sedang dalam perjalanan untuk menemukan kebenaran tentang nasibnya.'")
    print("'Aku pikir makan bersama di sini adalah cara yang baik untuk beristrahat sebentar.'")
    time.sleep(1.5)
    
    typing_effect("\nNovian mengangguk dengan pemahaman dan tersenyum lebar.", delay=0.04)
    time.sleep(1)
    
    print("\n'Ah, aku mengerti! Petualangan selalu membuat perut menjadi kosong dan jiwa menjadi lapar akan cerita.'")
    print("'Baiklah, biar aku tunjukkan kepadamu semua spesialisasi ku!'")
    print("'Pilih masakan mana yang menarik hatimu, dan aku akan membuatkan yang terbaik!'")
    
    print("\n" + "="*60 + "\n")
    time.sleep(2)

def food_selection_menu(nama):
    """Menu pilihan makanan di warung Novian"""
    food_menu = {
        "1": {
            "name": "🍜 MIE AYAM",
            "description": "Mie yang lembut dengan kuah kaldu ayam yang gurih, topping ayam kampung yang empuk.",
            "price": "15.000 Gold",
            "specialty": "Spesialisasi Rumahan Novian"
        },
        "2": {
            "name": "🍲 BAKSO",
            "description": "Bakso daging sapi premium yang kenyal, dalam kuah kaldu yang hangat dan nyaman.",
            "price": "20.000 Gold",
            "specialty": "Resep Rahasia Keluarga"
        },
        "3": {
            "name": "🥘 SOTO",
            "description": "Soto kuning yang pedas dan rempah, dengan berbagai sayuran dan daging yang lezat.",
            "price": "18.000 Gold",
            "specialty": "Bumbu Pilihan Premium"
        },
        "4": {
            "name": "🍚 NASI GORENG",
            "description": "Nasi yang dipanggang dengan bumbu istimewa, telur, dan berbagai isian yang nikmat.",
            "price": "17.000 Gold",
            "specialty": "Wajan Besar, Cita Rasa Besar"
        },
        "5": {
            "name": "🍗 AYAM GEPREK",
            "description": "Ayam digoreng renyah kemudian digepreksambil cabai pedas, sangat pedas dan nikmat.",
            "price": "16.000 Gold",
            "specialty": "Untuk Para Pencinta Pedas"
        }
    }
    
    print("🍽️  MENU PILIHAN MAKANAN\n")
    print("="*60)
    
    for key, food in food_menu.items():
        print(f"\n{key}. {food['name']}")
        print(f"   {food['description']}")
        print(f"   💰 {food['price']} | ⭐ {food['specialty']}")
    
    print("\n" + "="*60)
    
    while True:
        choice = input("\nPilih makanan (1-5): ")
        if choice in food_menu:
            break
        print("❌ Pilihan tidak valid! Silakan pilih 1-5.")
    
    return choice, food_menu

def food_interaction(nama, food_choice, food_menu):
    """Interaksi dengan Novian saat menikmati makanan"""
    selected_food = food_menu[food_choice]
    
    print("\n" + "="*60)
    typing_effect(f"Novian segera menyiapkan {selected_food['name']} untukmu dengan penuh antusiasme.", delay=0.04)
    print("="*60 + "\n")
    
    time.sleep(1.5)
    
    print(f"Beberapa saat kemudian...\n")
    time.sleep(1)
    
    typing_effect(f"'{selected_food['name']}' istimewamu sudah siap!", delay=0.04)
    time.sleep(1)
    
    print("\n✨ Novian meletakkan hidangan yang menggugah selera di hadapanmu.")
    time.sleep(1)
    
    print(f"\n{nama.upper()} mulai menyuap makanan itu dengan perlahan...")
    time.sleep(1.5)
    
    typing_effect("...dan matamu melebar karena rasa yang luar biasa nikmat!'", delay=0.04)
    time.sleep(1)
    
    print(f"\n'Wow! Ini... ini sangat lezat, Novian! Rasanya sempurna!'")
    time.sleep(1.5)
    
    print("\nNovian tertawa senang dan duduk kembali di hadapanmu.")
    time.sleep(1)
    
    print("\n'Syukurlah kamu menyukainya! Setiap hidangan yang aku buat adalah cinta dan passion.'")
    print("'Setelah bertahun-tahun di Liyue, makanan adalah cara terbaik aku untuk terhubung dengan orang-orang.'")
    time.sleep(1.5)
    
    print(f"\n'Begitu juga denganmu, {nama.upper()}. Aku bisa melihat dalam matamu ada cerita besar.'")
    print("'Cerita tentang pencarian, pengharapan, dan perjalanan yang panjang.'")
    time.sleep(1.5)
    
    print(f"\n{nama.upper()} menatap Novian dengan rasa penasaran.")
    time.sleep(1)
    
    print(f"\n'Bagaimana kamu bisa tahu begitu banyak? Hanya dari memandang seseorang?'")
    time.sleep(1.5)
    
    typing_effect("\nNovian tersenyum lembut dan melihat Lumina yang terbang di sekitar kepala mu.", delay=0.04)
    time.sleep(1)
    
    print("\n'Pengalaman, my friend. Dalam warung ini, aku melihat berbagai orang datang dan pergi.'")
    print("'Masing-masing membawa cerita mereka sendiri, mimpi mereka sendiri.'")
    print("'Tapi orang seperti dirimu... dan Lumina...'")
    print("'Kalian membawa aura yang berbeda. Sesuatu yang istimewa.'")
    time.sleep(1.5)
    
    typing_effect("\nLumina mendekati Novian dan bersinar dengan cahaya yang hangat.", delay=0.04)
    time.sleep(1)
    
    print("\n'Kamu memiliki mata yang bijak, Novian.'")
    print("'Kami berterima kasih atas makanan lezat ini dan juga kebijaksanaan yang kamu bagikan.'")
    time.sleep(1.5)
    
    print("\nNovian mengangkat gelas berisi air hangat sebagai tanda persahabatan.")
    time.sleep(1)
    
    print("\n'Mari kita bersulang untuk petualangan yang akan datang!'")
    print(f"'Semoga perjalananmu membawamu ke tempat yang kau cari, {nama.upper()}!'")
    print("'Dan jangan lupa, pintu warung ku selalu terbuka jika kamu ingin kembali.'")
    time.sleep(1.5)
    
    print(f"\n{nama.upper()} dan Lumina bersulang bersama Novian, hati terasa hangat.")
    time.sleep(2)
    
    print("\n" + "="*60)
    typing_effect("Momen indah ini akan kau kenang selamanya...", delay=0.04)
    print("="*60 + "\n")
    time.sleep(2)

def extended_novian_conversation(nama):
    """Percakapan lanjutan dengan Novian sebelum kedatangan pemimpin"""
    print("\n" + "="*60)
    typing_effect("💬 PERCAKAPAN MENDALAM DENGAN NOVIAN 💬", delay=0.05)
    print("="*60 + "\n")
    
    time.sleep(1.5)
    typing_effect("Setelah bersulang, suasana menjadi lebih santai dan intim.", delay=0.04)
    time.sleep(1)
    
    print(f"\n'Novian... aku ingin bertanya sesuatu, jika boleh.'")
    print("'Bagaimana kamu bisa menjalankan warung ini sendirian dan tetap penuh dengan kehangatan?'")
    time.sleep(1.5)
    
    typing_effect("\nNovian memandang Lumina, lalu kembali menatapmu dengan senyuman yang dalam.", delay=0.04)
    time.sleep(1)
    
    print("\n'Itu adalah pertanyaan yang baik, {nama.upper()}.'".format(nama=nama))
    print("'Sebenarnya, aku tidak pernah benar-benar sendirian di sini.'")
    print("'Ada seseorang yang selalu... menjaga dari kejauhan.'")
    time.sleep(1.5)
    
    typing_effect(f"\nTibalah sebuah kesan aneh di hati {nama}. Seolah ada sesuatu yang tidak terucapkan.", delay=0.04)
    time.sleep(1)
    
    print(f"\n'Seseorang? Siapa dia, Novian?'")
    print("'Seseorang yang penting bagimu?'")
    time.sleep(1.5)
    
    typing_effect("\nNovian tertawa dengan sedih, pandangannya melampaui jendela warung.", delay=0.04)
    time.sleep(1)
    
    print("\n'Ya... seseorang yang sangat penting.'")
    print("'Namun, mereka memilih untuk tetap diam dan tidak menunjukkan perasaan sebenarnya.'")
    print("'Itulah nasib orang-orang di posisi tinggi... mereka terpaksa menyembunyikan apa yang mereka rasakan.'")
    time.sleep(2)
    
    typing_effect("\nLumina bersinar dengan cahaya yang lebih redup, seolah merasakan kesedihan Novian.", delay=0.04)
    time.sleep(1)
    
    print("\n'Aku mengerti, Novian. Tapi percayalah... siapa pun orang itu, mereka pasti menghargaimu.'")
    time.sleep(1.5)
    
    typing_effect("\nTiba-tiba, pada saat itu...", delay=0.04)
    time.sleep(2)

def appearance_of_highest_leader(nama):
    """Kedatangan mendadak pemimpin tertinggi Liyue dengan wahyu tersembunyi"""
    print("\n" + "="*60)
    typing_effect("👑 SUARA KEKUASAAN 👑", delay=0.05)
    print("="*60 + "\n")
    
    time.sleep(1)
    typing_effect("Pintu warung terbuka dengan dramatis.", delay=0.04)
    time.sleep(1)
    
    typing_effect("Seorang wanita dengan pakaian mewah dan mahkota emas memasuki warung itu.", delay=0.04)
    time.sleep(1)
    
    print("""
    ╔════════════════════════════════════════╗
    ║     HE XIANREN - PEMIMPIN SUPREME      ║
    ║  (The Tianquan of the Qixing Council)  ║
    ║                                        ║
    ║          👑 金冠绝世 👑                ║
    ╚════════════════════════════════════════╝
    """)
    
    time.sleep(1.5)
    
    typing_effect("Auranya sempurna, matanya tajam namun tidak terbaca.", delay=0.04)
    time.sleep(1)
    
    print("\n'Novian.'")
    print("Suaranya berat dengan otoritas, namun ada kedalaman hati tersembunyi di dalamnya.")
    time.sleep(1.5)
    
    typing_effect("\nNovian langsung berdiri dan membungkuk dengan hormat.", delay=0.04)
    time.sleep(1)
    
    print("\n'Pemimpin tertinggi! Apa yang membawa Anda ke warung sederhana ini?'")
    time.sleep(1.5)
    
    typing_effect("\nHexianren tidak menjawab, matanya beralih ke arah mu dan Lumina.", delay=0.04)
    time.sleep(1)
    
    print("\n'Jadi... Anda adalah petualang yang baru tiba di Liyue.'")
    print(f"'{nama.upper()}... sebuah nama yang... akrab.'")
    time.sleep(1.5)
    
    typing_effect(f"\n{nama} merasakan angin dingin menjalari tubuhnya. Ada sesuatu di cara dia melihat...", delay=0.04)
    time.sleep(1)
    
    print(f"\n'Pemimpin... apakah kita pernah bertemu sebelumnya?'")
    time.sleep(1.5)
    
    typing_effect("\nHexianren berjalan mendekati, setiap langkah perlahan namun penuh makna.", delay=0.04)
    time.sleep(1)
    
    print("\n'Bertemu? Tidak... tapi aku mengenal ceritamu, {nama.upper()}.'".format(nama=nama))
    print("'Aku mengenal setiap langkah perjalananmu sejak awal.'")
    print("'Karena... aku adalah yang menjaga narasi dunia ini.'")
    time.sleep(1.5)
    
    typing_effect(f"\nLumina mendekati {nama}, cahayanya bergetar dengan kegemaran dan kehawatiran.", delay=0.04)
    time.sleep(1)
    
    print("\n'Dia... dia adalah yang memilku, {nama}.'".format(nama=nama))
    print("'Dia adalah sosok di balik semua ini.'")
    time.sleep(1.5)
    
    print(f"\n'Apa maksudmu, Lumina?' tanya '{nama.upper()} dengan bingung.")
    time.sleep(1)
    
    typing_effect("\nHexianren tersenyum tipis, suatu kelemahan yang jarang terlihat oleh dunia.", delay=0.04)
    time.sleep(1)
    
    print("\n'Aku adalah penjaga nasib petualang sejati. Ketika aku melihat calon yang layak...'")
    print("'Aku mengirimkan Lumina untuk membimbingmu melalui perjalanan yang telah ditakdirkan.'")
    print(f"'Semuanya... adalah rencana, '{nama.upper()}.'")
    time.sleep(2)
    
    typing_effect("\nHexianren berdiri di sebelahmu, jarak yang begitu dekat membuatmu dapat merasakan energinya yang luar biasa.", delay=0.04)
    time.sleep(1)
    
    print("\n'Aku telah menonton perjalananmu. Kemenangan melawan monster, percakapan dengan Lumina.'")
    print("'Setiap momen... aku mengamati dari balik layar.'")
    time.sleep(1.5)
    
    typing_effect("\nKemudian, untuk pertama kalinya, mata Hexianren menunjukkan emosi yang tulus.", delay=0.04)
    time.sleep(1)
    
    print("\n'Dan jika aku jujur denganku sendiri...'")
    print("'Ada sesuatu tentang dirimu yang membuatku ingin meninggalkan statusku dan hanya... berada di sini.'")
    print("'Namun, aku tidak bisa. Dunia ini membutuhkanku.'")
    time.sleep(1.5)
    
    typing_effect("\nHexianren melihat ke arah Novian dengan pandangan penuh arti.", delay=0.04)
    time.sleep(1)
    
    print("\n'Dan Novian... temanku yang setia. Kamu telah menjaga rahasia ini.'")
    print("'Menjagaku tetap manusia melalui kehangatan warungmu.'")
    print("'Walaupun aku tak pernah bisa mengatakannya dengan jelas.'")
    time.sleep(1.5)
    
    print(f"\n'{nama.upper()}, kamu akan menghadapi tantangan yang lebih besar ke depannya.'")
    print("'Tapi sekarang, kamu tahu kebenaran.'")
    print("'Kamu bukanlah kebetulan dalam cerita ini.'")
    print("'Kamu adalah takdir yang aku ciptakan... dengan harapan bahwa kamu bisa mengubah dunia.'")
    print("'Dan mungkin... mengubahku juga.'")
    time.sleep(2)
    
    print("\n" + "="*60)
    typing_effect("Rahasia terbesar kota Liyue telah terbuka di hadapanmu...", delay=0.04)
    print("="*60 + "\n")
    time.sleep(2)

def conflict_with_hexianren(nama):
    """Petualang mulai mempertanyakan kebenaran dan konflik dengan He Xianren"""
    print("\n" + "="*60)
    typing_effect("❓ KERAGUAN DAN PERTANYAAN ❓", delay=0.05)
    print("="*60 + "\n")
    
    time.sleep(1.5)
    typing_effect(f"{nama.upper()} terdiam, mencoba memproses semua informasi yang telah diungkapkan.", delay=0.04)
    time.sleep(1)
    
    print(f"\n'Tunggu... apakah yang kau katakan itu benar?'")
    print(f"'{nama.upper()} merasa kesal, keraguan mulai memenuhi pikirannya.")
    time.sleep(1.5)
    
    print(f"\n'Kamu mengatakan telah mengatur semuanya? Setiap langkah hidupku?'")
    print(f"'Itu berarti... aku hanya boneka dalam permainanmu?!'")
    time.sleep(1.5)
    
    typing_effect("\nHe Xianren melihat kemarahan di mata mu, ekspresinya menjadi serius.", delay=0.04)
    time.sleep(1)
    
    print("\n'Ya, aku mengatur semuanya... karena aku mencintaimu.'")
    print("'Setiap tantangan adalah uji coba untuk memperkuat dirimu.'")
    time.sleep(1.5)
    
    print(f"\n'MENCINTAI?! Kamu bahkan tidak menunjukkan perasaan itu!'")
    print(f"'Kamu hanya berdiri di sini seperti pemimpin dingin yang tidak peduli!'")
    print(f"'Jika benar-benar mencintaiku, mengapa kamu tidak pernah mengatakan sesuatu?!'")
    time.sleep(1.5)
    
    typing_effect("\nHe Xianren melangkah maju, energi supernatural mulai memancar darinya.", delay=0.04)
    time.sleep(1)
    
    print("\n'Karena aku adalah pemimpin tertinggi kota ini!'")
    print("'Cinta pribadi tidak boleh mengalahkan tanggung jawab saya terhadap dunia!'")
    print("'Itu adalah harga yang harus kuterima...'")
    time.sleep(1.5)
    
    print(f"\n'{nama.upper()} merasakan kemarahan yang belum pernah ada sebelumnya.")
    print(f"'Maka, jika cintamu tidak bisa mengatasi tanggung jawabmu...'")
    print(f"'Maka cintamu itu tidak nyata! Dan aku akan membuktikan bahwa kebenaranmu palsu!'")
    time.sleep(2)
    
    typing_effect("\nMata He Xianren berkilau, kekuatan gelap mulai mengitari tubuhnya.", delay=0.04)
    time.sleep(1)
    
    print("\n'Baiklah... jika itu yang kau inginkan... aku akan menunjukkan kepadamu kebenaran dengan cara lain.'")
    print("'Kita akan bertarung, dan melalui pertarungan itu, kau akan mengerti.'")
    
    print("\n" + "="*60)
    typing_effect("Pertarungan terakhir akan memulai...", delay=0.04)
    print("="*60 + "\n")
    time.sleep(2)

def battle_with_hexianren(nama, player_hp, player_attack, player_defense):
    """Pertarungan dengan He Xianren (50000 HP) dengan mekanik khusus"""
    print("\n" + "="*60)
    typing_effect("⚔️  PERTARUNGAN FINAL DIMULAI! ⚔️", delay=0.05)
    print("="*60 + "\n")
    
    time.sleep(1)
    print("""
    ╔════════════════════════════════════════╗
    ║      HE XIANREN - SUPREME LEADER       ║
    ║                                        ║
    ║  ❤️  HP: 50000 | Power Level: MAX ⚡  ║
    ╚════════════════════════════════════════╝
    """)
    
    time.sleep(1.5)
    
    enemy_current_hp = 50000
    player_current_hp = player_hp
    turn = 1
    bonus_effects = []
    
    while player_current_hp > 0 and enemy_current_hp > 0:
        print(f"\n--- PUTARAN {turn} ---")
        print(f"💪 {nama.upper()} HP: {player_current_hp} | 👑 He Xianren HP: {enemy_current_hp}")
        
        if bonus_effects:
            print(f"\n✨ Bonus aktif: ", end="")
            for effect in bonus_effects:
                print(f"{effect} ", end="")
            print()
        
        print("\n1. ⚔️  Basic Attack")
        print("2. 🔥 Skill")
        print("3. ⚡ Ultimate")
        
        while True:
            action = input("\nPilih aksi (1/2/3): ")
            if action in ["1", "2", "3"]:
                break
            print("❌ Pilihan tidak valid!")
        
        # Player attack
        if action == "1":
            action_name = "Basic Attack"
            damage = calculate_damage(player_attack, "basic")
        elif action == "2":
            action_name = "Skill"
            damage = calculate_damage(player_attack, "skill")
        else:  # action == "3"
            action_name = "Ultimate"
            damage = calculate_damage(player_attack, "ultimate")
        
        # He Xianren mengurangi damage secara signifikan
        damage_reduction = int(damage * 0.7)
        
        typing_effect(f"\n🗡️  {nama.upper()} menggunakan {action_name}!", delay=0.05)
        time.sleep(0.5)
        typing_effect(f"💥 Damage awal: {damage}, tapi He Xianren menyerap: {damage_reduction}%", delay=0.05)
        time.sleep(0.5)
        
        actual_damage = int(damage * 0.3)  # Hanya 30% yang efektif
        typing_effect(f"⚔️  Damage efektif: {actual_damage}", delay=0.05)
        
        enemy_current_hp -= actual_damage
        time.sleep(1)
        
        # Cek apakah HP tinggal 200
        if enemy_current_hp <= 200:
            print(f"\n👑 He Xianren HP: {enemy_current_hp}")
            time.sleep(1)
            break  # Keluar dari loop pertarungan
        
        # He Xianren counter attack
        time.sleep(1)
        enemy_damage = random.randint(500, 1500)
        actual_damage = max(50, enemy_damage - int(player_defense * 0.2))
        
        typing_effect(f"\n👑 He Xianren melancarkan serangan mengerikan!", delay=0.05)
        time.sleep(0.5)
        typing_effect(f"💥 Damage: {actual_damage}", delay=0.05)
        
        player_current_hp -= actual_damage
        time.sleep(1)
        
        # Setiap turn, berikan bonus effect baru
        bonus_effect_roll = random.choice(["💥 Damage +25%", "⚡ Attack +30%", "🛡️  Defense +40%"])
        bonus_effects.append(bonus_effect_roll)
        
        # Maksimal 3 bonus aktif
        if len(bonus_effects) > 3:
            bonus_effects.pop(0)
        
        typing_effect(f"\n✨ Kamu mendapat bonus: {bonus_effect_roll}", delay=0.05)
        time.sleep(1)
        
        if player_current_hp <= 0:
            print(f"\n💪 {nama.upper()} HP: 0 (Defeated!)")
            print("\n" + "="*60)
            typing_effect("💀 KEKALAHAN... 💀", delay=0.05)
            print("="*60 + "\n")
            return False
        
        print(f"\n💪 {nama.upper()} HP: {player_current_hp}")
        turn += 1
        time.sleep(2)
    
    # Pertarungan terhenti ketika HP He Xianren tinggal 200
    return True

def twin_sibling_revelation(nama):
    """Saudara kembar muncul dan mengungkapkan kebenaran"""
    print("\n" + "="*60)
    typing_effect("☁️  AWAN GELAP BERKUMPUL ☁️", delay=0.05)
    print("="*60 + "\n")
    
    time.sleep(1)
    typing_effect("Tiba-tiba, langit menjadi gelap dan awan hitam berkumpul di atas.", delay=0.04)
    time.sleep(1)
    
    typing_effect("Suara guntur yang menakutkan bergema di seluruh kota Liyue.", delay=0.04)
    time.sleep(1)
    
    typing_effect("Awan mulai bergerak, dan cahaya terang menembus kegelapan...", delay=0.04)
    time.sleep(2)
    
    print("""
    ✨✨✨ CAHAYA BERSINAR ✨✨✨
    
    Di balik awan, terlihat sosok manusia dengan sayap yang sangat indah.
    Cahaya emas memancar dari sayap tersebut.
    
         ╭─────────────────────╮
         │      LELUHUR       │
         │   DENGAN SAYAP EMAS │
         │   Keindahan yang    │
         │   Menakjubkan       │
         ╰─────────────────────╯
    """)
    
    time.sleep(2)
    
    typing_effect("Sosok itu turun perlahan, sayapnya bergerak dengan indah.", delay=0.04)
    time.sleep(2)
    
    print(f"\nSosok itu mendekati {nama.upper()}...")
    time.sleep(1)
    
    typing_effect("Dan kemudian... wajahnya nampak jelas.", delay=0.04)
    time.sleep(1.5)
    
    print(f"\n'{nama.upper()}... ini aku... saudaramu!'")
    time.sleep(1.5)
    
    typing_effect(f"\n{nama.upper()} terkejut, mata membuka lebar...", delay=0.04)
    time.sleep(1)
    
    print(f"\n'Saudara?! Kamu masih hidup? Selama ini aku mencarimu!'")
    time.sleep(1.5)
    
    typing_effect("\nSaudara kembar bersinar lebih terang, menampakkan senyuman hangat.", delay=0.04)
    time.sleep(1)
    
    print("\n'Aku tahu. Semuanya telah terobservasi dari tempat aku berada.'")
    print("'Aku ingin memberitahu dunia bahwa... monster itu bukan hanya makhluk gelap.'")
    print("'Monster itu adalah aku, tapi dalam bentuk lain.'")
    time.sleep(1.5)
    
    print(f"\n'Bagaimana? Apa maksudmu?' tanya {nama.upper()} dengan kebingungan.")
    time.sleep(1.5)
    
    typing_effect("\n'Saudara menjelaskan dengan tenang dan penuh kasih sayang.", delay=0.04)
    time.sleep(1)
    
    print("\n'Ini adalah cerita panjang. Monster itu adalah bentuk korup dari diriku.'")
    print("'He Xianren menyelamatkanku, mengurbankan perasaannya untuk membimbing dirimu.'")
    print("'Dia tidak bisa mengatakan cintanya karena dia harus fokus menyelamatkanku.'")
    print("'Setiap tantangan yang dia berikan adalah upaya untuk memperkuat dirimu.'")
    print("'Agar kau cukup kuat untuk menghadapi masa depan yang akan datang.'")
    time.sleep(2)
    
    typing_effect(f"\nMata {nama.upper()} mulai berair memahami segalanya.", delay=0.04)
    time.sleep(1)
    
    print(f"\n'Jadi... semuanya adalah untuk menyelamatkanmu?'")
    print(f"'Dan He Xianren... dia...'")
    time.sleep(1.5)
    
    print("\n'Ya. Dia mencintaimu sejak awal. Tapi dia tidak bisa menunjukkannya.'")
    print("'Sampai aku selamat dan takdir kita bersatu kembali.'")
    print("'Kini, tidak ada lagi yang menyembunyikan perasaan sebenarnya.'")
    time.sleep(2)
    
    typing_effect(f"\n{nama.upper()} mengangguk, pemahamannya yang baru telah sempurna.", delay=0.04)
    time.sleep(1)
    
    print(f"\n'{nama.upper()} berlari menuju He Xianren...")
    time.sleep(1)
    
    print("\n" + "="*60 + "\n")

def game_ending(nama):
    """Ending cerita dengan He Xianren"""
    print("="*60)
    typing_effect("💝 KESIMPULAN CERITA 💝", delay=0.05)
    print("="*60 + "\n")
    
    time.sleep(1.5)
    typing_effect(f"'{nama.upper()}, aku minta maaf...'", delay=0.04)
    time.sleep(1)
    
    print("\nHe Xianren menatapmu dengan mata penuh penyesalan dan cinta sejati.")
    time.sleep(1.5)
    
    print("\n'Maaf karena tidak bisa menunjukkan perasaanku dengan terbuka.'")
    print("'Maaf karena harus menyembunyikan kebenaran selama ini.'")
    print("'Tapi sekarang, tidak ada lagi yang perlu disembunyikan.'")
    time.sleep(1.5)
    
    typing_effect(f"\n'{nama.upper()} tersenyum dan meletakkan tangan pada hati He Xianren.", delay=0.04)
    time.sleep(1)
    
    print("\n'Aku mengerti sekarang. Dan aku memaafkanmu.'")
    print("'Cintamu... aku bisa merasakannya sekarang, dalam setiap keputusan yang kau buat.'")
    time.sleep(1.5)
    
    typing_effect("\nHe Xianren menutup matanya dan menghela nafas panjang, lega.", delay=0.04)
    time.sleep(1)
    
    print("\n'Terima kasih... {nama.upper()}. Kenan keluarga kita bersatu kembali, kita bisa memulai era baru.'".format(nama=nama))
    print("'Sebuah era di mana cinta dan tanggung jawab bisa berjalan beriringan.'")
    time.sleep(2)
    
    print("\n" + "="*60)
    typing_effect("✨ DAN KEMUDIAN, MEREKA HIDUP BAHAGIA SELAMANYA ✨", delay=0.05)
    print("="*60 + "\n")
    time.sleep(2)
    
    print("""
    ╔════════════════════════════════════════╗
    ║                                        ║
    ║            ℌ 𝔞 𝔯 𝔲 𝔢  𝔪 𝔦
    ║      ADVENTURE OF DESTINY COMPLETED    ║
    ║                                        ║
    ║          Thank you for playing!        ║
    ║                                        ║
    ╚════════════════════════════════════════╝
    """)
    
    time.sleep(3)

def restart_menu():
    """Menu untuk melanjutkan bermain atau selesai"""
    print("\n" + "="*60)
    typing_effect("Apa yang ingin kamu lakukan?", delay=0.05)
    print("="*60)
    
    print("\n1. 🔄 Mulai Cerita Dari Awal")
    print("2. ❌ Selesai Bermain")
    
    while True:
        choice = input("\nPilih (1/2): ")
        if choice in ["1", "2"]:
            break
        print("❌ Pilihan tidak valid!")
    
    if choice == "1":
        print("\n" + "="*60)
        typing_effect("Persiapkan dirimu untuk petualangan baru...", delay=0.05)
        print("="*60 + "\n")
        time.sleep(2)
        game_utama()
    else:
        print("\n" + "="*60)
        typing_effect("Terima kasih telah bermain!", delay=0.05)
        typing_effect("Sampai jumpa di petualangan berikutnya!", delay=0.05)
        print("="*60 + "\n")
        return False
    
    return True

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
    while True:  # Loop untuk menu ready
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
        
        if story_choice == "1":
            break  # Lanjut ke cerita
        else:
            typing_effect("Kamu sedang bersiap diri...", delay=0.05)
            time.sleep(2)
            # Kembali ke loop menu
    
    # Tampilkan story sesuai lokasi
    if pilihan == "1":
        intro_gunung_emas(nama)
    else:
        intro_pantai_mutiara(nama)
    
    # Tampilkan companion
    show_companion()
    
    # Pilihan lanjut atau tunggu
    while True:  # Loop untuk menu continue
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
        
        if continue_choice == "1":
            break  # Lanjut ke pertarungan
        else:
            typing_effect("Kamu berbincang dengan Lumina, mempersiapkan diri untuk membaca masa depan...", delay=0.04)
            time.sleep(2)
            # Kembali ke loop menu
    
    # Encounter dengan musuh
    print("\n" + "="*50)
    typing_effect("Tiba-tiba, suara gemuruh terdengar dari kejauhan...", delay=0.05)
    time.sleep(1)
    typing_effect("Sebuah makhluk gelap muncul dari balik kabut!", delay=0.05)
    time.sleep(1)
    typing_effect("'Lumina! Bersiaplah!'", delay=0.05)
    print("="*50 + "\n")
    time.sleep(2)
    
    # Dapatkan gacha item untuk pertarungan pertama
    current_gacha_item = gacha_item()
    
    # Mulai pertarungan
    battle_system(nama, final_hp, final_attack, final_defense, current_gacha_item)
    
    # Story setelah kemenangan - Lumina dan petualang berbincang
    story_after_victory(nama)
    
    # Story kedatangan di Liyue
    story_liyue_arrival(nama)
    
    # Menu pilihan makanan
    food_choice, food_menu = food_selection_menu(nama)
    
    # Interaksi dengan Novian saat menikmati makanan
    food_interaction(nama, food_choice, food_menu)
    
    # Percakapan lanjutan dengan Novian
    extended_novian_conversation(nama)
    
    # Kedatangan pemimpin tertinggi Liyue
    appearance_of_highest_leader(nama)
    
    # Konflik dan pertanyaan petualang terhadap He Xianren
    conflict_with_hexianren(nama)
    
    # Pertarungan dengan He Xianren
    battle_result = battle_with_hexianren(nama, final_hp, final_attack, final_defense)
    
    if battle_result:
        # Saudara kembar muncul dan mengungkap kebenaran
        twin_sibling_revelation(nama)
        
        # Ending cerita
        game_ending(nama)
        
        # Menu restart
        restart_menu()
    else:
        print("\n" + "="*60)
        typing_effect("Perjalananmu berakhir di sini...", delay=0.05)
        print("="*60 + "\n")
    
    
if __name__ == "__main__":
    game_utama()