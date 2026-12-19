import edu.mit.csail.sdg.alloy4.A4Reporter;
import edu.mit.csail.sdg.ast.*;
import edu.mit.csail.sdg.parser.CompUtil;
import edu.mit.csail.sdg.sim.SimInstance;
import edu.mit.csail.sdg.translator.*;
import java.io.*;
import java.util.Arrays;

public class Batch {
    public static void main(String[] args) throws Exception {
        var module = CompUtil.parseEverything_fromFile(A4Reporter.NOP, null,
                args.length == 0 ? "policy.als" : args[0]);
        if (args.length != 0) {
            for (var command: module.getAllCommands()) {
                var result = TranslateAlloyToKodkod.execute_command(A4Reporter.NOP,
                        module.getAllReachableSigs(), command, new A4Options());
                boolean sat = result.satisfiable();
                System.out.println(command.label + (sat ? " SAT" : " UNSAT"));
                if (sat != (command.expects == 1)) throw new AssertionError(command);
            }
            return;
        }
        Func answer = null;
        for (Func f: module.getAllFunc()) if (f.label.endsWith("/answer")) answer = f;
        var reader = new BufferedReader(new InputStreamReader(System.in));
        for (String line; (line = reader.readLine()) != null;) {
            Expr[] row = Arrays.stream(line.split(" ")).mapToInt(Integer::parseInt)
                    .mapToObj(ExprConstant::makeNUMBER).toArray(Expr[]::new);
            var instance = new SimInstance(module, 32, 0);
            int value = instance.cint(answer.call(row));
            if (instance.wasOverflow() || value < 0) throw new IllegalArgumentException(line);
            System.out.println(value);
        }
    }
}
