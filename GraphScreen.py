from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.uix.screenmanager import Screen

import matplotlib.pyplot as plt

class GraphScreen(Screen):
    def __init__(self, **kwargs):
        super(GraphScreen, self).__init__(**kwargs)
        self.graph_images_all = ['graph1.png', 'graph2.png', 'graph3.png', 'graph4.png']
        self.graph_images_current = ['graph1.png', 'graph2.png']  # Graphes pour la période actuelle
        self.build_ui()

    def build_ui(self):
        main_layout = BoxLayout(orientation='horizontal', padding=10, spacing=10)

        left_layout = BoxLayout(orientation='vertical', size_hint=(0.3, 1), padding=10, spacing=10)

        up_layout = BoxLayout(orientation='vertical', size_hint=(1, 0.1), padding=10, spacing=10)

        right_layout = BoxLayout(orientation='vertical', size_hint=(0.7, 1), padding=10, spacing=10)
        grid_layout = GridLayout(cols=2, rows=2, size_hint=(1, 0.9), padding=10, spacing=10)

        title = Label(
            text="Graphique Matplotlib",
            size_hint=(1, 1),
            font_size='20sp',
            halign='center',
            valign='middle',
            text_size=(Window.width * 0.7, None)
        )
        up_layout.add_widget(title)

        right_layout.add_widget(up_layout)

        self.graph_images = self.graph_images_current  # Par défaut, afficher les graphes de la période actuelle

        # Ajouter les images des graphes dans le layout
        for graph in self.graph_images:
            graph_image = Image(
                source=graph,
                allow_stretch=True,
                size_hint=(0.9, 0.9),
                pos_hint={'center_x': 0.5, 'center_y': 0.5}
            )
            grid_layout.add_widget(graph_image)

        right_layout.add_widget(grid_layout)

        # Boutons pour sélectionner les périodes et afficher les graphes
        btn_current_period = Button(
            text="Afficher Période Actuelle",
            size_hint=(0.6, None),
            height=50,
            pos_hint={'center_x': 0.5},
            font_size='16sp'
        )
        btn_current_period.bind(on_release=self.show_current_period)
        left_layout.add_widget(btn_current_period)

        btn_all_graphs = Button(
            text="Afficher Tous les Graphes",
            size_hint=(0.6, None),
            height=50,
            pos_hint={'center_x': 0.5},
            font_size='16sp'
        )
        btn_all_graphs.bind(on_release=self.show_all_graphs)
        left_layout.add_widget(btn_all_graphs)

        btn_to_main = Button(
            text="Retour au Menu",
            size_hint=(0.6, None),
            height=50,
            pos_hint={'center_x': 0.5},
            font_size='16sp'
        )
        btn_to_main.bind(on_release=self.go_to_main)
        left_layout.add_widget(btn_to_main)

        main_layout.add_widget(left_layout)
        main_layout.add_widget(right_layout)

        self.add_widget(main_layout)

    def create_graphs(self):
        plt.figure(figsize=(5, 5))
        plt.plot([1, 2, 3, 4], [10, 20, 25, 30], label=f'Graph')
        plt.xlabel('X')
        plt.ylabel('Y')
        plt.title(f'Mon Graphique')
        plt.legend()
        filename = f"graph.png"
        plt.savefig(filename)
        plt.close()

    def go_to_main(self, instance):
        self.manager.current = 'drag_drop'

    def show_current_period(self, instance):
        """
        Affiche les graphes de la période actuelle (par défaut).
        """
        self.graph_images = self.graph_images_current
        self.update_graph_display()

    def show_all_graphs(self, instance):
        """
        Affiche tous les graphes disponibles.
        """
        self.graph_images = self.graph_images_all
        self.update_graph_display()

    def update_graph_display(self):
        """
        Met à jour l'affichage des graphes en fonction de la sélection (période actuelle ou tous).
        """
        # Effacer les anciens graphes affichés
        for widget in self.children:
            if isinstance(widget, BoxLayout):
                for child in widget.children:
                    if isinstance(child, GridLayout):
                        child.clear_widgets()

        # Recharger les graphes en fonction de la période choisie
        right_layout = self.children[0].children[1]
        grid_layout = GridLayout(cols=2, rows=2, size_hint=(1, 0.9), padding=10, spacing=10)
        
        for graph in self.graph_images:
            graph_image = Image(
                source=graph,
                allow_stretch=True,
                size_hint=(0.9, 0.9),
                pos_hint={'center_x': 0.5, 'center_y': 0.5}
            )
            grid_layout.add_widget(graph_image)
        
        right_layout.add_widget(grid_layout)
