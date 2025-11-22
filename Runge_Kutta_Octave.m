function main()
    use_default = input('Use default settings? (Y/n): ', 's');

    if lower(strtrim(use_default)) == 'n'
        try
            x0 = input('Enter x0: ');
            y0_val = input('Enter y(x0): ');
            y1_val = input('Enter y''(x0): ');
            h = input('Enter step size h: ');
            a = input('Enter a: ');
            b = input('Enter b: ');
            y0 = [y0_val; y1_val];
            steps = round((b - a)/h);
            system = @default_diff_equation;
        catch
            disp('Invalid input. Using default values.');
            x0 = 0.0;
            y0 = [4.0; -3.0];
            h = 0.1;
            steps = 10;
            system = @default_diff_equation;
        end
    else
        x0 = 0.0;
        y0 = [4.0; -3.0];
        h = 0.1;
        steps = 10;
        system = @default_diff_equation;
    end

    [x_vals, y_vals] = solve_Runge_Kutta_diff(system, x0, y0, h, steps);
    y_an = get_y_actual(x_vals);

    namings = {'x', 'R-K (4)', 'Exact value', 'Error'};
    fprintf('%3s  %15s  %14s  %8s\n', namings{1}, namings{2}, namings{3}, namings{4});
    fprintf('==================================================\n');
    for i = 1:length(x_vals)
        y_num = y_vals(1,i);
        fprintf('%6.2f  %12.6f  %12.6f  %12.3e\n', x_vals(i), y_num, y_an(i), abs(y_num - y_an(i)));
    end

    figure;
    plot(x_vals, y_vals(1,:), 'o-', 'MarkerSize', 3); hold on;
    plot(x_vals, y_an, '--');
    title('Runge-Kutta (4) and true values plot');
    xlabel('x'); ylabel('y(x)');
    grid on;
    legend('Runge-Kutta (4)', 'true values');
end

function y = get_y_actual(x)
    y = 2*exp(x) - 5*sin(x) + 2*cos(x);
end

function dy = default_diff_equation(x, y)
    dy = zeros(2,1);
    dy(1) = y(2);
    dy(2) = 4*exp(x) - y(1);
end

function [x_values, y_values] = solve_Runge_Kutta_diff(func, x0, y0, h, steps)
    x_values = x0;
    y_values = y0;
    x = x0;
    y = y0;

    for i = 1:steps
        k1 = func(x, y);
        k2 = func(x + h/2, y + h*k1/2);
        k3 = func(x + h/2, y + h*k2/2);
        k4 = func(x + h, y + h*k3);
        y = y + (h/6)*(k1 + 2*k2 + 2*k3 + k4);
        x = x + h;
        x_values = [x_values, x];
        y_values = [y_values, y];
    end
end