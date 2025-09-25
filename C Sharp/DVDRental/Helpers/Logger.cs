using System;
using System.IO;

namespace DVDRental.Helpers
{
    public static class Logger
    {

        //  Path to the Logs folder next to the exe
        private static readonly string LogFolderPath =
            Path.Combine(AppDomain.CurrentDomain.BaseDirectory, "Logs");


        //Get the path to the current day's log file
        private static string GetLogFilePath()
        {
            string fileName = $"log_{DateTime.Now:yyyy-MM-dd}.txt";
            return Path.Combine(LogFolderPath, fileName);
        }

  
        //  Write a line to the log file
        private static void Write(string level, string message)
        {
            try
            {
                if (!Directory.Exists(LogFolderPath))
                    Directory.CreateDirectory(LogFolderPath);

                string logLine =
                    $"[{DateTime.Now:yyyy-MM-dd HH:mm:ss}] [{level}] {message}{Environment.NewLine}";
                File.AppendAllText(GetLogFilePath(), logLine);
            }
            catch
            {
                // If writing to the log gives an error, ignore it
            }
        }

 
        // Method for normal info messages
        public static void Info(string message) => Write("INFO", message);


        //  Method for logging error with exception only
        public static void Error(Exception ex) =>
            Write("ERROR", $"{ex.Message}{Environment.NewLine}{ex.StackTrace}");

        // Method for logging error with custom message and exception
        public static void LogError(string message, Exception ex) =>
            Write("ERROR", $"{message}{Environment.NewLine}{ex.Message}{Environment.NewLine}{ex.StackTrace}");
    }
}
