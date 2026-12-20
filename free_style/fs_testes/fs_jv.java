package fs_testes;

import java.util.Scanner;

public class fs_jv {
    public static void main(String[] args){
        //System.out.println("Hello World!");
    System.out.println("Calculadora de área de cículo\n");
        //double pi = 3.1415926535;

        Scanner in = new Scanner(System.in);

        System.out.println("Insira o raio:");
        int r = in.nextInt();

        in.nextLine();
        double t = Math.PI * Math.pow(r,2);
        System.out.printf("Area do círculo: %.2f%n", t);

        in.close();
       }
}