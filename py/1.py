import seaborn as sns
import matplotlib.pyplot as plt
sns.set_theme(style="white", context="notebook")
titanic = sns.load_dataset("titanic")
corr = titanic.corr(numeric_only=True)
sns.heatmap(corr, annot=True, cmap="vlag", center=0, cbar_kws={"label":
"Correlación"})
plt.title("Matriz de correlación (Titanic)")
plt.show()