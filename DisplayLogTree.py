from kivy.core.window import Window
from kivy.properties import StringProperty, ListProperty, ObjectProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from FilterFiles import FilterFiles
from datetime import datetime, timedelta

class LogExplorer(BoxLayout):
    """
    LogExplorer affiche les logs de la semaine correspondant à la date sélectionnée et permet de naviguer dans le temps.
    """

    log_directory = StringProperty()
    selected_files = ListProperty()
    selected_date = StringProperty()
    on_files_selected = ObjectProperty(None)

    def __init__(self, log_directory, on_file_selected=None, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.size_hint = (1, 1)
        self.filter_files = FilterFiles()
        self.on_file_selected = on_file_selected  

        # Layout principal pour centrer la navigation en haut
        self.top_layout = BoxLayout(size_hint=(1, 0.1), padding=(10, 10), spacing=10)
        
        # Bouton pour la semaine précédente
        self.prev_button = Button(text="<", size_hint=(0.1, 1))
        self.prev_button.bind(on_release=self.prev_week)
        self.top_layout.add_widget(self.prev_button)

        # Label pour afficher la date sélectionnée, centré
        self.date_label = Label(text="Sélectionnez une date", size_hint=(0.8, 1), font_size=20, halign='center')
        self.top_layout.add_widget(self.date_label)

        # Bouton pour la semaine suivante
        self.next_button = Button(text=">", size_hint=(0.1, 1))
        self.next_button.bind(on_release=self.next_week)
        self.top_layout.add_widget(self.next_button)

        self.add_widget(self.top_layout)

        # Label pour afficher "Pas de données disponibles" si nécessaire
        self.no_data_label = Label(text="", size_hint=(1, 0.05), font_size=16)
        self.add_widget(self.no_data_label)

        if log_directory:
            self.update_directory(log_directory, datetime.today().strftime('%d/%m/%y'))  # Format original conservé

    def update_directory(self, new_directory, selected_date):
        """
        Met à jour la liste des logs et vérifie si des logs sont disponibles pour la semaine.
        """
        self.log_directory = new_directory
        self.selected_date = selected_date
        self.date_label.text = f"Logs de la semaine du {selected_date}"

        logs = self.get_week_logs(new_directory, selected_date)

        if logs:
            self.no_data_label.text = ""  # Masquer le message s'il y a des logs
        else:
            self.no_data_label.text = "Pas de données disponibles"

        # Envoi des logs à l'affichage principal via callback
        if self.on_file_selected:
            self.on_file_selected(logs)

    def get_week_logs(self, directory, selected_date):
        """
        Récupère uniquement les logs correspondant à la semaine sélectionnée.
        """
        try:
            date_obj = datetime.strptime(selected_date, '%d/%m/%y')  # Format original conservé
        except ValueError:
            date_obj = datetime.strptime(selected_date, '%Y-%m-%d')  # Format alternatif

        start_week = date_obj - timedelta(days=date_obj.weekday())  # Lundi de la semaine
        end_week = start_week + timedelta(days=6)  # Dimanche de la semaine

        return self.filter_files.get_logs_in_date_range(directory, start_week, end_week)

    def prev_week(self, instance):
        """Recule d'une semaine et met à jour les logs."""
        current_date = datetime.strptime(self.selected_date, '%d/%m/%y')
        new_date = current_date - timedelta(days=7)
        self.update_directory(self.log_directory, new_date.strftime('%d/%m/%y'))

    def next_week(self, instance):
        """Avance d'une semaine et met à jour les logs."""
        current_date = datetime.strptime(self.selected_date, '%d/%m/%y')
        new_date = current_date + timedelta(days=7)
        self.update_directory(self.log_directory, new_date.strftime('%d/%m/%y'))
