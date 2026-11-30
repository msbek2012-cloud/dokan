# Do'kon cheki dasturi

print("=" * 40)
print("      🛒  CODIIAL DO'KONI  🛒")
print("=" * 40)

jami_summa = 0

for i in range(1, 4):
    print(f"\n--- Mahsulot {i} ---")
    narx = float(input(f"  Narxini kiriting (so'm): "))
    soni = int(input(f"  Sonini kiriting: "))
    mahsulot_summasi = narx * soni
    jami_summa += mahsulot_summasi
    print(f"  Mahsulot {i} summasi: {mahsulot_summasi:,.0f} so'm")

qqs = jami_summa * 12 / 112  # 12% QQS jami summa ichida

print("\n" + "=" * 40)
print("           CHEK YAKUNI")
print("=" * 40)
print(f"  Jami summa:   {jami_summa:,.0f} so'm")
print(f"  Shu jumladan QQS (12%): {qqs:,.0f} so'm")
print("=" * 40)
print("    Xaridingiz uchun rahmat!")
print("=" * 40)

