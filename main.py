class hero:
    def __init__(self, nama, role, darah, damage, hero_type="baik"):
        self.nama = nama
        self.role = role
        self.max_darah = darah 
        self.darah = darah
        self.damage = damage
        self.hero_type = hero_type
        self.is_rage = False 
        
        if self.role == "Minion":
            print(f"👹 Minion {self.nama} Muncul!")
        elif self.role == "Boss":
            print(f"👺 Boss {self.nama} Telah Muncul!")
        else:
            print(f"✨ Hero {self.nama} ({self.role}) telah di summon!")

    def __str__(self):
        if self.darah <= 0:
            return f"💀 [{self.nama}] - Status: MATI"
        else:
            return f"❤️ [{self.nama}] - HP: {self.darah}/{self.max_darah}"

    def attack(self, musuh):
        if self.darah <= 0 or musuh.darah <= 0: return
        
        total_damage = self.damage
        # Logika Rage Mode
        if self.role == "Boss" and self.darah <= 250:
            if not self.is_rage:
                print(f"\n😈 {self.nama} memasuki RAGE MODE!")
                self.is_rage = True
            total_damage *= 2

        musuh.darah -= total_damage
        if musuh.darah < 0: musuh.darah = 0
        
        # Output Status Detail
        print(f"⚔️ {self.nama} menyerang {musuh.nama}!")
        print(f"   [ Damage: {total_damage} | Sisa HP {musuh.nama}: {musuh.darah} ]")
        if musuh.darah == 0: print(f"   🚩 {musuh.nama} TELAH TEWAS!")

    def skill(self, musuh):
        if self.darah <= 0 or musuh.darah <= 0: return
        
        skill_dmg = self.damage * 4
        print(f"🔥 {self.nama} MENGELUARKAN SKILL ULTIMATE!!")
        musuh.darah -= skill_dmg
        if musuh.darah < 0: musuh.darah = 0
        
        print(f"   [ Damage Skill: {skill_dmg} | Sisa HP {musuh.nama}: {musuh.darah} ]")
        if musuh.darah == 0: print(f"   🚩 {musuh.nama} TEWAS OLEH SKILL {self.nama}!")

    def minum_potion(self):
        if self.darah <= 0: return
        self.darah += 50
        if self.darah > self.max_darah: self.darah = self.max_darah
        print(f"🧪 {self.nama} minum Potion. HP menjadi: {self.darah}")

yuuki = hero("Yuuki Wakura", "Tank", 200, 10)
tenka = hero("Tenka Izumo", "Assasin", 150, 47)
varvara = hero("Varvara Pilipenko", "Mage", 110, 30)
shuuki = hero("Shuuki", "Minion", 70, 5)
shikoku = hero("Shikoku", "Boss", 500, 52)

print("\n--- PHASE 1: LAWAN SHUUKI ---")
tenka.attack(shuuki)
varvara.attack(shuuki)

print("\n--- PHASE 2: PERSIAPAN ---")
yuuki.minum_potion()
tenka.minum_potion()
varvara.minum_potion()

print("\n--- PHASE 3: MENUJU RAGE MODE ---")
tenka.attack(shikoku)
varvara.attack(shikoku)
tenka.attack(shikoku)
varvara.attack(shikoku)
tenka.attack(shikoku)
varvara.attack(shikoku)
tenka.attack(shikoku) # Boss mode Range

print("\n--- PHASE 4: AMUKAN BOSS & PENGORBANAN ---")
shikoku.attack(yuuki)
shikoku.attack(yuuki) 
shikoku.attack(varvara)
shikoku.attack(tenka)

print("\n--- PHASE 5: SERANGAN TERAKHIR ---")
tenka.attack(shikoku)
tenka.skill(shikoku)

print("\n" + "="*45)
print("HASIL AKHIR PERTEMPURAN")
print("="*45)
print(yuuki)
print(tenka)
print(varvara)
print(shuuki)
print(shikoku)
print("="*45)