list_angka = [1, 2, 3, 4, 5]
print(list_angka)

#hapus satu angka di belakang
angka_yang_terhapus = list_angka.pop()

print('angka yang terhapus:', angka_yang_terhapus)
print(list_angka)

list_buah = ['Mangga','Jambu','Jeruk','Jambu']

#hapus item pertama dengan nilai 'jambu'
list_buah.remov('Jambu')
print(list_buah)

list_buah - ['Mangga','Jambu','Jeruk','Jambu']
print(list_buah)

del list_buah[1]
print(list_buah)

del list_buah[0:2]
print(list_buah)

