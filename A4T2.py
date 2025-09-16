file1 = open('output.txt','w')
write= input('Enter text to write to the file:')
file_writing = file1.write(write)            #writing
print(write)
file1.close()
print("Data successfully written to 'output.txt'.")

file1 = open('output.txt','a')
new_write= input('Enter additional text to append to the file:')
file_appending = file1.write(new_write)      #appending
print(new_write)
file1.close()
print("Data successfully appended.")

print("Final content of 'output.txt':")

file1 = open('output.txt','r')               #reading final content from 'output.txt'
file_reading= file1.read()
print(file_reading)
file1.close()
