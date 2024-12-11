# GraphBlockPerUsers.py
import matplotlib.pyplot as plt
from kivy.uix.boxlayout import BoxLayout
from kivy_matplotlib_widget.uix.graph_subplot_widget import MatplotFigureSubplot

class GraphBlockPerUsers(BoxLayout):
    def __init__(self, **kwargs):
        super(GraphBlockPerUsers, self).__init__(**kwargs)
        self.orientation = 'vertical'
        self.padding = 0
        self.spacing = 0
        self.build_ui()

    def build_ui(self):
        # Ajouter un graphique Matplotlib
        self.fig, self.ax = plt.subplots(1, 1)
        self.ax.set_title('Blocages par utilisateurs')

        # Créer le widget MatplotFigureSubplot
        self.figure_widget = MatplotFigureSubplot()
        self.figure_widget.figure = self.fig

        # Ajouter le widget au layout principal
        self.add_widget(self.figure_widget)

    def updateGraph(self, data):
        """
        Update the graph with new data.

        Args:
            data (pd.DataFrame): The new data to display in the graph.
        """
        self.ax.clear()
        if 'utilisateur' in data.columns:
            print(data['utilisateur'])
            user_counts = data['utilisateur'].value_counts()
            user_counts.plot(kind='bar', ax=self.ax)
            print(user_counts)
            self.ax.set_title('Blocages par utilisateurs')
            self.ax.set_xlabel('Utilisateurs')
            self.ax.set_ylabel('Nombre de blocages')
        else:
            self.ax.set_title('Aucune donnée de blocage par utilisateur disponible')
        self.figure_widget.figure.canvas.draw_idle()  # Utiliser draw_idle pour mettre à jour le widget