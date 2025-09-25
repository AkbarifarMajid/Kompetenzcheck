using System;
using System.Collections.Generic;
using System.Linq;
using DVDRental.Models;

namespace DVDRental.Services
{
    // LINQ-based helper methods for parsing movie lists (without DB calls)
    public static class FilmAnalysisService
    {
        // Average length (minutes) ignoring nulls. Returns null if no usable data.

        public static double? Calculate_Average_Length_Service(IEnumerable<Film> films)
        {
            if (films == null) return null;

            var lengths = films
                .Where(f => f.Length.HasValue)
                .Select(f => (double)f.Length.Value);

            return lengths.Any() ? lengths.Average() : (double?)null;
        }


        // Get shortest film (by Length). Null if none has Length.
        public static Film Get_Shortest_Film_Service(IEnumerable<Film> films)
        {
            if (films == null) return null;
            return films
                .Where(f => f.Length.HasValue)
                .OrderBy(f => f.Length.Value)
                .FirstOrDefault();
        }



        // Get longest film (by Length). Null if none has Length.
        public static Film Get_LongestFilm_Service(IEnumerable<Film> films)
        {
            if (films == null) return null;
            return films
                .Where(f => f.Length.HasValue)
                .OrderByDescending(f => f.Length.Value)
                .FirstOrDefault();
        }


        //  Search on Title 
        public static List<Film> Search_By_Title_Service(IEnumerable<Film> films, string text)
        {
            if (films == null || string.IsNullOrWhiteSpace(text))
                return films?.ToList() ?? new List<Film>();

            var t = text.Trim();
            return films
                .Where(f => !string.IsNullOrEmpty(f.Title) &&
                            f.Title.IndexOf(t, StringComparison.OrdinalIgnoreCase) >= 0)
                .ToList();
        }


    }
}
