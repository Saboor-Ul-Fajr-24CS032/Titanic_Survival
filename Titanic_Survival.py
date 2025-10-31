import pandas as pd
df = pd.read_csv('titanic.csv')
print(df)

# checking how many null cells we have
print(df.isnull().sum())

# Taking the mean of age to put it into the data
avg= df['Age'].mean()

# Now putting this value in
df['Age'] = df['Age'].fillna(avg)
print(df.isnull().sum())

# when cleaning the cabin, I can delete all the columns in a type of search
# where it is not necessary, but not here,
df['Cabin'] = df['Cabin'].fillna('Unknown')
print(df.isnull().sum())

# Now renaming the Pclass, Cause what does it mean no one knows clearly
df.rename(columns= {'Pclass':'PassengerClass'}, inplace=True)
print(df.columns)

# Now cleaning Embarked, it just has two points that are missing, so why not
# put those values which are in most.
mode_value = df['Embarked'].mode()[0]
df['Embarked']= df['Embarked'].fillna(mode_value)
print(df.isnull().sum())

# Now I am checking if there are any other duplicates that I miss,
# and I am gonna delete them
print(df.duplicated().sum())
# in the case of any duplicates, I have 0 duplicates, so comments below
# df.drop_duplicates(inplace=True)
# print(df.duplicated().sum())

# Checking if they all have correct data types
print(df.dtypes)

#Correlation
sel_col= ['Age', "Fare", 'Survived']
df[sel_col].corr()
