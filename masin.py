#cari ili teyin edirik
current_year = 2026

#istifadecinin melumatlarinin alinmasi
user_name = input("adinizi daxil edin ")
user_age = int(input("yasinizi daxil edin "))
user_weight = float(input("cekinizi daxil edin"))
user_heigt = float(input("boyunuzu daxil edin"))
hourly_salary = float(input("saatliq qazanc"))
worked_hours = float(input("isleme saati"))

#dogum ilinin hesablanmasi
birty_year = current_year - user_age

# BMI (beden kutlesi indeksi) hesablanmasi 
body_mass_index = user_weight / (user_heigt ** 2)

#umumi maasin hesablanmasi
total_salary = hourly_salary * worked_hours

#neticelerin seliqeli capi 
print("\n" + "="*30)
print("hesablama neticeleri")
print("="*30)
print(f"istifadeci adi:     {user_name}")
print(f"yas:                {user_age}")
print(f"dogum ili:          {birty_year}")
print(f"BMI neticesi:       {body_mass_index}")
print(f"umumi maas:         {total_salary}")
print("="*30)

