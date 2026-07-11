matn = input("Matn kiriting: ")
natija = "".join(belgi for belgi in matn if not belgi.isdigit())
print(natija)
