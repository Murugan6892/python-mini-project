try:
#user_input
    user_input = input('\nWelcome to Contact Book\n1. Add Contact' \
    '\n2. View Contacts\n3. Search Contact' \
    '\n4. Delete Contact\n5. Exit\nEnter Your Choice: ')

    if not user_input.isdigit() :
        print('🔊 Invalid Redcsult.You Must Enter from 1-5 only!')
    else:
        user_input_int = int(user_input)

        if user_input_int < 1 or user_input_int > 6:
            print('🔊 Invalid Result.You Must Enter from 1-5 only!')

    # Add Contact
        else:
            def add_contact():
                    name = input('Enter Name: ')                      #To get a input for name
                    phone_number = input('Enter Phone: ')             #To get a input for phone number
                    email  = input('Enter Email: ')                   #To get a input for email
                    address = input('Enter Address: ')                #To get a input for address
                    
    # To open & save in contact.txt file
                    contact = open('contact.txt','a')
                    contact.write (f"Enter Name: {name}\n")
                    contact.write (f"Enter Phone: {phone_number}\n")
                    contact.write (f"Enter Email: {email}\n")
                    contact.write (f"Enter Address: {address}\n\n")
                    contact.close()
                    print('Contact Saved Successfully!')
                    
    # View Contacts
            def view_contacts():
                    print('')
                    print('Contacts')
                    print('')
                    view_contact = open('contact.txt','r')                    #To open the file
                    print(view_contact.read())                                #To read  the contacts
                    view_contact.close()                                      #To close the file
                    
    # Search Contacts
            def search_contacts():
                search_input = input('Enter a name or phone number:')                    #To get a input for search the contact
                with open('contact.txt', 'r') as search_contact_list:                    #open & close the contact file
                 search_contact_file = search_contact_list.read().strip().split('\n\n')  #To read & split the contacts
                
                found = False
                for output_contact in search_contact_file:                               #Match the file with the file
                    if search_input.lower() in output_contact.lower():                   #If the input is matched with the file
                            print('Contact Found:')
                            print(output_contact)                                        #To print the matched contact
                            found = True
                    
                if not found:
                        print('Contact Not Found')
                

    # Delete Contact
            def delete_contact():
                delete_input = input('Enter a name or phone number to delete:')           #To get a input for delete the contact
                with open('contact.txt', 'r') as delete_contact_list:                     
                 delete_contact_file = delete_contact_list.read().strip().split('\n\n')
                new_contact_file = []                                                     #To create a new contact list

                found = False
                for output_delcontact in delete_contact_file:
                    if delete_input.lower() in output_delcontact.lower():                   
                        print('Contact Found:')
                        print(output_delcontact)
                        print('Contact Deleted Successfully')
                        found = True
                        
                    else:
                        new_contact_file.append(output_delcontact)                        #To add the contact to the new list

                if not found:
                            print('Contact Not Found')
                with open('contact.txt', 'w') as delete_contact_file:                    #Rewrite the contact file with the new list
                    delete_contact_file.write('\n\n'.join(new_contact_file))
                    
        
    # Exit
            def exit_contact():
                print('Exiting the Contact Book. Goodbye!')

    # Calling the functions by number
            if user_input_int == 1:
                add_contact()
            elif user_input_int == 2:
                view_contacts()
            elif user_input_int == 3:
                search_contacts()
            elif user_input_int == 4:
                delete_contact()
            elif user_input_int == 5:
                exit_contact()
except ValueError:
     print('🔊 Invalid Result.You Must Enter from 1-5 only!')
except Exception as e:
     print(f'An error occured: {e}')