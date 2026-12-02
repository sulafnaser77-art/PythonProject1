from KeremD.oop_example.person import Person

noa_artist=Person(True,24,"Noa Kirl")
danial_football=Person(False,30,"Danial Perez")
noa_tax=noa_artist.get_tax_data(2000)
danial_tax=danial_football.get_tax_data(5000)
if noa_tax>danial_tax:
    print(f"Noa has the higher tax rate and it is {noa_tax}")
else:
    print(f"Danial has the higher tax rate and it is {danial_tax}")
noa_age=noa_artist.is_age_more_25(24,"Noa kirl")
danial_age=danial_football.is_age_more_25(30,"Danial Perez")
danial_football.get_private_name("Danial Perez")
print("End of test")