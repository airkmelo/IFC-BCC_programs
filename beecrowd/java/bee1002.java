import java.io.IOException;
import java.util.Locale;
import java.util.Scanner;

public class bee1002 {
    public static void main(String[] args) throws IOException{
        //System.out.println("Hello World!");
        double pi = 3.14159;
        Locale.setDefault(Locale.US);

        Scanner n = new Scanner(System.in);

        double r = n.nextDouble();
        n.nextLine();

        System.out.printf("A=%.4f%n",Math.pow(r, 2)*pi);
        n.close();
    }
}