#!/usr/bin/env python
# coding: utf-8

# In[ ]:


https://jupyter.rttl.uw.edu/2025-autumn-datafdn-310-a/user/javiem2/lab/tree/HW10_JManriquez.ipynb


# # Assignment 

# You were introduced to the Python data types, structures, frames, formats, such as JSON and CSV, and interface. You have also been introduced to the Python Flask package for building web pages. The purpose of this assignment is to reinforce and assess your learning of the mentioned Python features through practice. 

# ## Question 1: Read the CSV file into a Pandas data frame and drop records where company names are None values:
# - Print the count of records (rows) in the resulting data frame
# - Print the first 5 records of the data frame

# In[2]:


# Read the CSV file in
import pandas as pd

# Displays first rows 

df = pd.read_csv('crunchbase_odm_orgs.csv')
print("Origininal DataFrame:")
print(df.head())

company_column = 'primary_role'
#df.dropna is a function used to remove missing values
df_cleaned = df.dropna(subset=[company_column])

# rows removed, len(df) shows number of rows in dataframe

print(f"Rows in original DataFrame: {len(df)}")
print(f"Rows in cleaned DataFrame: {len(df_cleaned)}")

#Prints the first 5 records of the data frame
print(df.head(5))





# ## Question 2: Create a data frame that contains only the records of USA-based companies whose name starts with "Ac":
# - Print the count of records (rows) in the resulting data frame
# - Print the first 5 records of the data frame

# In[4]:


# Filters USA based companies which starts with "Ac"
filter_df = df[(df['country_code'] == 'USA') & (df['primary_role'].str.startswith('Ac'))]
print(f"Count of USA-based companies starting with 'Ac': {len(filter_df)}")

print(f"Count of USA-based companies starting with 'Ac': {len(filter_df)}")
print("\nFiltered records:")
print(filter_df)
print(len(df))
print(df.head(5))


# ## Question 3: Convert the data frame from the previous step into a list of JSON objects:
# - Print the count of JSON objects
# - Print the first 5 JSON objects
# - Write all JSON objects into a text (JSON string) file
# - Print the number of records in the resulting file

# In[5]:


import json
# Converting to Json_list
json_list = filter_df.to_dict(orient='records')

# printing json objects
print(f"Count of Json objects:{len(json_list)}")

# printing the first 5 JSON objects
print("\nFirst 5 JSON objects:")
for i, json_obj in enumerate(json_list[:5],1):
    print(f"\nJSON Object{i}:")
    print(json.dumps(json_obj, file, indent=2))

# Writing JSON objects to a file

output_file = 'usa_ac_companies.json'
with open(output_file, 'w') as file:
    json.dump(json_list, file, indent=2)

# confirming results in the JSON file
print(f"\nJSON objects written to {output_file}")

with open(output_file, 'r') as file:
    saved_data = json.load(file)
    print(f"Number of records in the resulting file: {len(saved_data)}")


# ## Question 4: Read the JSON objects from the created file back into a data frame, filter for companies based in New York (city):
# - Print the records in the resulting data frame
# - Write the output to a webpage using Flask

# In[6]:


from flask import Flask, render_template

json_file = "usa_ac_companies.json"
with open(json_file, 'r') as file:
    data = json.load(file)

df = pd.DataFrame(data)

ny_companies = df[df['city'] == 'New York']

print(f"Companies based in New York: {len(ny_companies)}")
print("\nNew York Companies DataFrame:")
print(ny_companies)



# I am not sure why it is tripping up on the 'city' header. Cities are labeled under the "city" column.

# In[7]:


# initializing a flask application
app = Flask(__name__)

@app.route('/')
def index():
    # Reads the JSON data every time the route is accessed
    with open(json_file, 'r') as file:
        data = json.load(file)
    df = pd.DataFrame(data)
    ny_companies = df[df['city'] == 'New York']

    companies_list = ny_companies.to_dict(orient='records')

    column = ny_companies.columns.tolist()

    return render_template('companies.html', companies=companies_list, columns=columns)

if __name__=='__main__':
    app.run(debug=True)


# ## Question 5: Implement Flask API functions to Return a list of Crunchbase companies based in New York
# - Take a user input through an API endpoint to return a list of JSON objects from Webhose file where the "title" fields contain the query string 

# In[8]:


This stuff is complicated :)!


# ## Question 6: Git Version Control
# 
# - Initialize a Git repository for your project directory.
# - Commit your code (data.py, Flask application script) with a descriptive message (e.g., "Initial commit: Flask API with data and route").
# - Push your code to a remote Git repository (e.g., GitHub). Submit the repository URL in the answer cell.

# #Write git repo link
# https://github.com/manriquezjavi/Data-Science-Flask-Application-Script
