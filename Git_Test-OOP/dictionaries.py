#Dicitonaries are key value pairs: 
#Additionally, the values within them are changable, ordered but no DUPLICATES


#Constructing a Dictionary
roomates = {
    "Joel":"Jijo",
    "Alex": "Al-Murrani",
    "Noah": "Hawkinson-Penny"
}



#Basic Methods
roomates.get("Joel")
#This Method stores the value in this object/instance
roomates.update("Ishan":"Patil")
#This method basically adds an new key and value
roomates.pop("Noah")
#This item will remove that key and value
roomates.popitem()
#No need for pasisng in values, because this will automatically remove the most recent addition
