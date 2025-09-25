using DVDRental.Models;
using DVDRental.Repositories;
using DVDRental.Services;
using System.Collections.ObjectModel;
using System.Configuration;
using System.Linq;
using System.Threading.Tasks;

namespace DVDRental.ViewModels
{
  
    //  ViewModel for Films screen Holds data lists, calls repository my DB and service (LINQ)

    public class MainViewModel
    {
        // -------------------- Fields and Category --------------------

        private readonly FilmRepository myRepository;

        public MainViewModel()
        {
            // read connection string from App.config and create repository
            string connStr = ConfigurationManager.ConnectionStrings["MyZDFConnection"].ConnectionString;
            myRepository = new FilmRepository(connStr);
        }

        // -------------------- Observable Collections (for UI binding) --------------------

        //Films list displayed in DataGrid UI binds to this
        public ObservableCollection<string> Categories { get; } = new ObservableCollection<string>();


        // Category names for ComboBox Action, Comedy, ...
        public ObservableCollection<Film> Films { get; } = new ObservableCollection<Film>();


        // -------------------- Stats (LINQ results) --------------------


        //Average film length (minutes), computed(mohasebe shode) by LINQ.
        public double? AverageLength { get; private set; }


        // Shortest film (by Length), computed by LINQ.
        public Film ShortestFilm { get; private set; }


        // Longest film (by Length), computed by LINQ.
        public Film LongestFilm { get; private set; }



        // -------------------- Load methods --------------------

        // Load all films from DB into Films collection for the grid
        public async Task Load_AllFilms_Async_VM()
        {
            Films.Clear();

            var films = await myRepository.Get_AllFilm_Async_Repo(); // DB → list<Film>
            foreach (var f in films)
                Films.Add(f);
        }

      
        //Load all categories from DB into Categories collection for ComboBox
        public async Task Load_AllCategoriesName_Async_VM()
        {
            Categories.Clear();

            var cats = await myRepository.Get_AllCategoriesName_Async_Repo(); // DB list as string
            foreach (var c in cats)
                Categories.Add(c);
        }


        //Load films for a selected category (using view film_list).
        public async Task Load_FilmsBySelectCategory_Async_VM(string category)
        {
            Films.Clear();

            var films = await myRepository.Get_ByCategory_Async_Repo(category); // DB qury list<Film> just title/year/length
            foreach (var f in films)
                Films.Add(f);
        }



        // -------------------- CRUD folder call repository, then refresh UI list --------------------


        // Insert new film (DB) and also add it to Films (UI).
        public async Task<bool> Add_NewFilm_Async_VM(Film newFilm)
        {
            var ok = await myRepository.Insert_NewFilm_Async_Repo(newFilm); // DB insert sets FilmId via LastInsertedId
            if (ok)
            {
                Films.Add(newFilm); // UI add
            }
            return ok;
        }


        //Update film in DB and force DataGrid to refresh by replacing the row.
        public async Task<bool> Update_Film_Async_VM(Film film)
        {
            var ok = await myRepository.Update_Film_Async_Repo(film); // DB update
            if (ok)
            {
                // find existing item in the collection
                var existing = Films.FirstOrDefault(f => f.FilmId == film.FilmId);
                if (existing != null)
                {
                    // replace with a NEW instance to force UI refresh

                    int i = Films.IndexOf(existing);
                    Films[i] = new Film
                    {
                        FilmId = film.FilmId,
                        Title = film.Title,
                        ReleaseYear = film.ReleaseYear,
                        Length = film.Length,
                        RentalRate = film.RentalRate
                    };
                }
            }
            return ok;
        }


        // Delete film in DB and also remove it from Films (UI)
        public async Task<bool> DeleteFilmAsync(Film film)
        {
            var ok = await myRepository.Delete_Film_Async_Repo(film.FilmId); // DB delete
            if (ok)
            {
                Films.Remove(film); // UI remove
            }
            return ok;
        }

        
        // -------------------- LINQ-based analysis --------------------

     
        //Caleclate LINQ statistics from current Films (Average/Shortest/Longest).
        public Task Calecolate_StatsAsync_Vm()
        {
            var list = Films.ToList(); // copy to IEnumerable for service

            AverageLength = FilmAnalysisService.Calculate_Average_Length_Service(list);
            ShortestFilm = FilmAnalysisService.Get_Shortest_Film_Service(list);
            LongestFilm = FilmAnalysisService.Get_LongestFilm_Service(list);

            return Task.CompletedTask;
        }


        // -------------------- Extra LINQ filter (search by title) --------------------


        //  Filter current(Feli) Films by title  
        public void SearchFilms_ByTitle_VM(string text)
        {
            var filtered = FilmAnalysisService.Search_By_Title_Service(Films, text);

            Films.Clear();
            foreach (var f in filtered)
                Films.Add(f);
        }
    }
}
