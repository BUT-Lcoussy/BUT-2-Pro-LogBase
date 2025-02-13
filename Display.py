from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import Screen
from DisplayData import DisplayData
from batchOpen import batchOpen
from DisplayLogTree import LogExplorer

class Display(Screen):
    """
    Screen that contains the DisplayArray and manages its layout.
    """

    def __init__(self, fileOrDirectoryPath, **kwargs):
        super(Display, self).__init__(**kwargs)
        self.fileOrDirectoryPath = fileOrDirectoryPath
        self.build_ui()

    def build_ui(self):
        """
        Build the user interface of the Display screen.
        """
        main_layout = BoxLayout(orientation='vertical', padding=0, spacing=0)  # 🔹 Passé en vertical

        # 🔹 Nouveau layout pour LogExplorer + SwitchGraphButton
        header_layout = BoxLayout(orientation='vertical', size_hint=(1, 0.2), padding=10, spacing=10)

        # 🔹 Affichage du tableau de données (DisplayArray)
        self.displayData = DisplayData()

        # 🔹 LogExplorer (sélection de logs)
        self.logExplorer = LogExplorer(log_directory=self.fileOrDirectoryPath, on_file_selected=self.on_file_selected)

        # 🔹 Bouton pour switch entre Data et Graph
        switchGraphButton = BoxLayout(orientation='vertical', size_hint=(1, 0.1), padding=10, spacing=10)
        switchGraphButton.add_widget(self.displayData.handleSwitchGraph)

        # Ajout du LogExplorer et du bouton dans le header
        header_layout.add_widget(self.logExplorer)
        header_layout.add_widget(switchGraphButton)

        # 🔹 Layout principal avec header + tableau
        main_layout.add_widget(header_layout)  # LogExplorer + bouton en haut
        main_layout.add_widget(self.displayData)  # Tableau en dessous

        self.add_widget(main_layout)

    def on_file_selected(self, selected_files):
        """
        Callback function to handle file selection in LogExplorer.

        Args:
            selected_files (list of str): List of selected file paths.
        """
        dataLost = self.displayData.displayLost.update_table_lost(selected_files)
        dataBlocked = self.displayData.displayBlocked.update_table_blocked(selected_files)
        self.displayData.displayStat.updateGraph(self.displayData.displayBlocked.df_combined_blocked, self.displayData.displayLost.df_combined_lost)
