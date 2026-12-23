import java.io.IOException;
import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;


public class bee1047 {

    public static List<Integer> verif(List<Integer> x) {
        //System.out.println("Hello World!");

        int sh = x.get(0);
        int sm = x.get(1);

        int eh = x.get(2);
        int em = x.get(3);

        int x0 = 0;
        int y = 0;

        List<Integer> x1 = new ArrayList<>(List.of(x0, y));

        if (eh >= sh && em >= sm){
            //System.out.println("working");
            int hrs = eh - sh;
            int mns = em - sm;

            x1.set(0, hrs);
            x1.set(1, mns);
            if (hrs == 0 && mns == 0) {
                x1.set(0, 24);
                x1.set(1, 0);
            }
        } else if (eh > sh && sm > em){
            //System.out.println("Halo");
            int hrs = eh - sh - 1;
            int mns = 60 -  (sm - em);
        
            x1.set(0, hrs);
            x1.set(1, mns);
        } else if (sh > eh && sm >= em) {
            int hrs = 24 - (sh - eh) - 1;
            int mns = 60 - (sm - em);

            x1.set(0, hrs);
            x1.set(1, mns);
        } else if (sh > eh && sm <= em) {
            int hrs = 24 - (sh - eh) - 1;
            int mns = 60 - (em - sm);
            
            x1.set(0, hrs);
            x1.set(1, mns);
        } else if (sh == eh && sm > em) {
            int hrs = 23;
            int mns = 60 - (sm - em);

            x1.set(0, hrs);
            x1.set(1, mns);
        } 

        return x1;
    }
    public static void main(String[] args) {

        Scanner s = new Scanner(System.in);

        int a = s.nextInt();
        int b = s.nextInt();
        int c = s.nextInt();
        int d = s.nextInt();

        List<Integer> tims = new ArrayList<>();

        tims.add(a);
        tims.add(b);
        tims.add(c);
        tims.add(d);
        
        s.close();

        List<Integer> tms = verif(tims);

        System.out.println("O JOGO DUROU "+ tms.get(0) + " HORA(S) E "+ tms.get(1) + " MINUTO(S)");
        
    }
}