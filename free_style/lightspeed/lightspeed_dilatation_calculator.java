package lightspeed;

import java.util.Scanner;
import java.util.Locale;


public class lightspeed_dilatation_calculator {
    public static void main(String[] args) {
        //int c = 300_000_000;

        Scanner s = new Scanner(System.in);
        s.useLocale(Locale.US);
        //InputStream method -- just for Strings
        //InputStream lt = System.in;
        //InputStream yt = System.in;

        System.out.println("Insira o tempo que a luz leva para percorrer a distancia da sua preferência: ");
        double lsd = s.nextDouble();
        s.nextLine();

        System.out.println("Insira o tempo que você leva para percorrer a mesma distância para um observador externo: ");
        double yv = s.nextDouble();

        s.nextLine();
        s.close();
        double yc = lsd/yv;

        double rtime = yv/( 1/ (Math.pow(1 - Math.pow(yc, 2), 0.5) ) );

        
        System.out.printf("Você está a %.2f%% da velocidade da luz \n", yc*100);

        System.out.printf("O tempo que passou para você na viagem foi de %.4f unidades temporais%n", rtime);
    }
}