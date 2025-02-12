from kivy.core.window import Window
from kivy.properties import StringProperty, ListProperty, ObjectProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.recycleview import RecycleView
from FilterFiles import FilterFiles
from datetime import datetime, timedelta

class LogExplorer(BoxLayout):
    """
    LogExplorer affiche les logs de la semaine correspondant à la date sélectionnée.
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

        # Label pour afficher la date sélectionnée
        self.date_label = Label(text="Sélectionnez une date", size_hint=(1, 0.1), font_size=20)
        self.add_widget(self.date_label)

        # ScrollView pour lister les logs
        self.scroll_view = ScrollView(size_hint=(1, 0.9))
        self.log_list = RecycleView()
        self.scroll_view.add_widget(self.log_list)
        self.add_widget(self.scroll_view)

        if log_directory:
            self.update_directory(log_directory, datetime.today().strftime('%Y-%m-%d'))

    def update_directory(self, new_directory, selected_date):
        """
        Met à jour la liste des logs pour afficher uniquement ceux de la semaine sélectionnée.
        """
        self.log_directory = new_directory
        self.selected_date = selected_date
        self.date_label.text = f"Logs de la semaine du {selected_date}"

        logs = self.get_week_logs(new_directory, selected_date)
        self.display_logs(logs)

    def get_week_logs(self, directory, selected_date):
        """
        Récupère tous les logs de la semaine correspondant à la date sélectionnée.
        """
        try:
            date_obj = datetime.strptime(selected_date, '%d/%m/%y')  # Format reçu
        except ValueError:
            date_obj = datetime.strptime(selected_date, '%Y-%m-%d')  # Format par défaut
        start_week = date_obj - timedelta(days=date_obj.weekday())  # Lundi de la semaine
        end_week = start_week + timedelta(days=6)  # Dimanche de la semaine
        
        return self.filter_files.get_logs_in_date_range(directory, start_week, end_week)

    def display_logs(self, logs):
        """
        Affiche les logs sous forme de liste.
        """
        list_adapter = ListAdapter(data=logs, cls=Label)
        self.log_list.adapter = list_adapter
