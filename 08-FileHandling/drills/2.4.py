employees_file = 'it_company.csv'
position_file = 'software_engineer.txt'

# Position
job_title = 'Software Engineer'

# write selected employees to a file
with open(employees_file) as file:
   with open(position_file, 'w') as position:
      for line in file:
         if job_title in line:
            position.write(line)