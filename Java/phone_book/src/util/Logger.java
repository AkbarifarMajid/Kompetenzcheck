package util;

import java.io.File;
import java.io.FileOutputStream;
import java.io.PrintWriter;
import java.io.StringWriter;
import java.nio.charset.StandardCharsets;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;

public final class Logger {
    private static final File LOG_DIR = new File("logs");
    private static final DateTimeFormatter TS = DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm:ss");

    private static File file() {
        if (!LOG_DIR.exists()) LOG_DIR.mkdirs();
        String name = "log_" + java.time.LocalDate.now() + ".txt";
        return new File(LOG_DIR, name);
    }

    private static synchronized void write(String level, String msg) {
        String line = "[" + level + "] " + TS.format(LocalDateTime.now()) + " - " + msg + System.lineSeparator();
        try (FileOutputStream fos = new FileOutputStream(file(), true)) {
            fos.write(line.getBytes(StandardCharsets.UTF_8));
        } catch (Exception ignore) { }
    }

    public static void info(String m)  { write("INFO", m); }
    public static void warn(String m)  { write("WARN", m); }
    public static void error(String m) { write("ERROR", m); }

    public static void exception(Throwable ex) {
        String msg = ex.getMessage() + System.lineSeparator();
        StringWriter sw = new StringWriter();
        ex.printStackTrace(new PrintWriter(sw));
        write("EXCEPTION", msg + sw);
    }
}
