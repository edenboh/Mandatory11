import pandas as pd
data = pd.Series([1, 3, 5, 7, 9])
""" print(data)

print("Mean:", data.mean())
print("Median:", data.median())
print("Standard Deviation:", data.std())
print("Variance:", data.var()) """

data = {
    'Name': ['John', 'Anna', 'Peter', 'Linda'],
    'Age': [28, 34, 29, 32],
    'City': ['New York', 'Paris', 'Berlin', 'London']
}

df = pd.DataFrame(data)
#print(df)
City = df['Name'] 
df.sort_values(by='Age')
#print(df.groupby('City')['Age'].mean() )
#print(df.head() )



data = {
    'Book Title': ['The Great Gatsby', 'To Kill a Mockingbird', '1984', 'Pride and Prejudice', 'The Catcher in the Rye', 'after'],
    'Author': ['F. Scott Fitzgerald', 'Harper Lee', 'George Orwell', 'Jane Austen', 'J.D. Salinger','anna todd'],
    'Genre': ['Classic', 'Classic', 'Dystopian', 'Classic', 'Classic','romance'],
    'Price': [10.99, 8.99, 7.99, 11.99, 9.99,12.99],
    'Copies Sold': [500, 600, 800, 300, 450,700]
}

df = pd.DataFrame(data)
#print(df.head())
#print(df.describe())
#print(df.info())
#print(df.sort_values(by='Price'))
#print(df[df['Copies Sold']>500])
print(df.groupby('Genre')['Copies Sold'].sum())