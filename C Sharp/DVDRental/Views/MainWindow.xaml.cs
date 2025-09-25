using DVDRental.Models;
using DVDRental.ViewModels;
using System.Windows;

namespace DVDRental.Views
{
    public partial class MainWindow : Window
    {
        private MainViewModel myViewModel;

        public MainWindow()
        {
            InitializeComponent();
            myViewModel = new MainViewModel();
            DataContext = myViewModel;
            this.Loaded += MainWindow_Loaded;
        }

        private async void MainWindow_Loaded(object sender, RoutedEventArgs e)
        {
            await myViewModel.Load_AllCategoriesName_Async_VM();
            await myViewModel.Load_AllFilms_Async_VM();
            DataContext = null; DataContext = myViewModel;
        }

        // ----------------- Helpers: read and validate form -----------------

        //  Read user input from TextBoxes and validate

        private bool Try_ReadFilmForm_xaml(out string title, out int? year, out int? length, out decimal rate)
        {
            title = txtTitle.Text != null ? txtTitle.Text.Trim() : "";
            year = null;
            length = null;
            rate = 0m;

            if (string.IsNullOrWhiteSpace(title))
            {
                MessageBox.Show("Title is required.");
                return false;
            }

            // Year 
            var ytxt = txtYear.Text != null ? txtYear.Text.Trim() : "";
            if (ytxt.Length > 0)
            {
                int y;
                if (!int.TryParse(ytxt, out y) || y < 1900 || y > 2100)
                {
                    MessageBox.Show("Year must be a number between 1900 and 2100 (or leave empty).");
                    return false;
                }
                year = y;
            }

            // Length 
            var ltxt = txtLength.Text != null ? txtLength.Text.Trim() : "";
            if (ltxt.Length > 0)
            {
                int l;
                if (!int.TryParse(ltxt, out l) || l < 0)
                {
                    MessageBox.Show("Length must be a non-negative number (or leave empty).");
                    return false;
                }
                length = l;
            }

            // Rate (required, non-negative)
            var rtxt = txtRate.Text != null ? txtRate.Text.Trim() : "";
            decimal r;
            if (!decimal.TryParse(rtxt, out r) || r < 0)
            {
                MessageBox.Show("Rate must be a non-negative decimal (e.g., 4.99).");
                return false;
            }
            rate = r;

            return true;
        }


        // Fill the form when a row is selected
        private void dataGridFilms_SelectionChanged(object sender, System.Windows.Controls.SelectionChangedEventArgs e)
        {
            var f = dataGridFilms.SelectedItem as Film;
            if (f != null)
            {
                txtTitle.Text = f.Title;
                txtYear.Text = f.ReleaseYear.HasValue ? f.ReleaseYear.Value.ToString() : "";
                txtLength.Text = f.Length.HasValue ? f.Length.Value.ToString() : "";
                txtRate.Text = f.RentalRate.ToString("0.##");
            }
        }


        // Empty Form
        private void ClearForm()
        {
            txtTitle.Text = "";
            txtYear.Text = "";
            txtLength.Text = "";
            txtRate.Text = "";
        }


        // ----------------- Buttons -----------------

        //Load all file from DB
        private async void BtnLoad_Click(object sender, RoutedEventArgs e)
        {
            await myViewModel.Load_AllFilms_Async_VM();
        }

        //  ADD using user input
        private async void BtnAdd_Click(object sender, RoutedEventArgs e)
        {
            string title; int? year; int? length; decimal rate;
            if (!Try_ReadFilmForm_xaml(out title, out year, out length, out rate))
                return;

            var film = new Film
            {
                Title = title,
                ReleaseYear = year,
                Length = length,
                RentalRate = rate
            };

            var ok = await myViewModel.Add_NewFilm_Async_VM(film); // Insert_NewFilm_Async_Repo sets FilmId via LastInsertedId
            MessageBox.Show(ok ? "Film added." : "Failed to add film.");
            if (ok) ClearForm();
        }

        //  UPDATE selected using user input
        private async void BtnUpdate_Click(object sender, RoutedEventArgs e)
        {
            var selected = dataGridFilms.SelectedItem as Film;
            if (selected == null)
            {
                MessageBox.Show("Please select a Film first.");
                return;
            }

            string title; int? year; int? length; decimal rate;
            if (!Try_ReadFilmForm_xaml(out title, out year, out length, out rate))
                return;

            selected.Title = title;
            selected.ReleaseYear = year;
            selected.Length = length;
            selected.RentalRate = rate;

            var ok = await myViewModel.Update_Film_Async_VM(selected);
            MessageBox.Show(ok ? "Film updated." : "Failed to update film.");
        }

        //  Delete selected using user input
        private async void BtnDelete_Click(object sender, RoutedEventArgs e)
        {
            var selectedFilm = dataGridFilms.SelectedItem as Film;
            if (selectedFilm != null)
            {
                var result = MessageBox.Show(
                    "Are you sure you want to delete the Film? '" + selectedFilm.Title + "' ",
                    "Delete !!!", MessageBoxButton.YesNo, MessageBoxImage.Warning);

                if (result == MessageBoxResult.Yes)
                {
                    var ok = await myViewModel.DeleteFilmAsync(selectedFilm);
                    MessageBox.Show(ok ? "Film is deleted" : "Error by delete the Film");
                    if (ok) ClearForm();
                }
            }
            else
            {
                MessageBox.Show("Please select a Film !");
            }
        }

        //Show Status in Ui
        private async void BtnStats_Click(object sender, RoutedEventArgs e)
        {
            await myViewModel.Calecolate_StatsAsync_Vm();
            DataContext = null; DataContext = myViewModel;
        }

        //  Search by name using user input
        private async void BtnSearch_Click(object sender, RoutedEventArgs e)
        {
            string text = txtSearch.Text != null ? txtSearch.Text.Trim() : "";

            if (string.IsNullOrWhiteSpace(text))
                await myViewModel.Load_AllFilms_Async_VM();
            else
                myViewModel.SearchFilms_ByTitle_VM(text);

            DataContext = null; DataContext = myViewModel;
        }

        //Find Gategroy List
        private async void BtnCategory_Click(object sender, RoutedEventArgs e)
        {
            var selected = cmbCategory.SelectedItem as string;
            if (string.IsNullOrEmpty(selected))
            {
                MessageBox.Show("Please select a category ");
                return;
            }

            await myViewModel.Load_FilmsBySelectCategory_Async_VM(selected);
            DataContext = null; DataContext = myViewModel;
        }
    }
}
