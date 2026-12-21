'''
# simple matplotlib example
import matplotlib.pyplot as plt

marks = [70, 85, 90, 75, 80]

plt.plot(marks)
plt.title("Marks Over 5th Semester")
plt.xlabel("Semester")
plt.ylabel("Marks")
plt.show()

#simple seaborn example
import seaborn as sns
sns.histplot(data=marks)

plt.title("Distribution of Marks")
plt.xlabel("Marks")

plt.show()
'''

#example of histogram using matplotlib
import matplotlib.pyplot as plt

marks = [20, 25, 30, 35, 40, 45, 45, 50, 55, 60,
         65, 65, 70, 75, 80, 85, 90, 95]

plt.hist(marks, bins=5, edgecolor="red")

plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")

plt.show()

#example of histogram using seaborn
import seaborn as sns
sns.histplot(data=marks, bins=5, kde=True)
plt.title("Distribution of Student Marks using Seaborn")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

#example of kernel density estimation using seaborn
import seaborn as sns
import matplotlib.pyplot as plt

marks = [20, 25, 30, 35, 40, 45, 45, 50, 55, 60,
         65, 65, 70, 75, 80, 85, 90, 95]

sns.kdeplot(marks, fill=True)
sns.kdeplot(marks, bw_adjust=0.5, label="Small bandwidth")
sns.kdeplot(marks, bw_adjust=2, label="Large bandwidth")

plt.legend()

plt.title("KDE Distribution of Marks")
plt.xlabel("Marks")
plt.ylabel("Density")


plt.show()

#example of box plot using matplotlib
import seaborn as sns
import matplotlib.pyplot as plt

salary = [20000, 22000, 25000, 27000, 30000,
          32000, 35000, 40000, 45000, 500000]

sns.boxplot(x=salary)

plt.title("Salary Distribution")
plt.xlabel("Salary")

plt.show()

#violin plot using seaborn
import seaborn as sns
import matplotlib.pyplot as plt

marks = [35, 40, 45, 50, 55, 60, 65, 70, 75, 80,
         85, 90, 95]

sns.violinplot(y=marks)

plt.title("Distribution of Student Marks")

plt.show()


#countplot using seaborn
import seaborn as sns
import matplotlib.pyplot as plt

departments = [
    "CSE", "ECE", "CSE", "MECH",
    "ECE", "CSE", "CIVIL", "CSE"
]

sns.countplot(x=departments)

plt.title("Students by Department")
plt.xlabel("Department")
plt.ylabel("Number of Students")

plt.show()

#example of scatter plot 
import seaborn as sns
import matplotlib.pyplot as plt

hours = [1, 2, 3, 4, 5, 6, 7, 8]
marks = [30, 35, 40, 50, 55, 65, 75, 90]

sns.scatterplot(x=hours, y=marks)

plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")

plt.show()

#pairplot using seaborn
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("iris")

sns.pairplot(df, hue="species")

plt.show()

#heatmap using seaborn
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("iris")

correlation = df.select_dtypes(
    include="number"
).corr()

sns.heatmap(correlation, annot=True, cmap="coolwarm")

plt.title("Feature Correlation Heatmap")

plt.show()

