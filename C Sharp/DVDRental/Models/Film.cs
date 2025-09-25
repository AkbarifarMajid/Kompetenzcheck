namespace DVDRental.Models
{
    public class Film
    {
        public int FilmId { get; set; }
        public string Title { get; set; }
        public int? ReleaseYear { get; set; }
        public int? Length { get; set; }
        public decimal RentalRate { get; set; }
    }
}
