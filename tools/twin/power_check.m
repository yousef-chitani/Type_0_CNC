% Second, independent calculation of tools/twin/power.py in MATLAB (D-512): plug current and bay heat (docs/must-verify.md 2.3, 2.4).
% Run: "C:/Program Files/MATLAB/R2026b/bin/matlab.exe" -batch "run('tools/twin/power_check.m')"
aux = 150/.87 + 30/.9 + 60 + 20;                             % W at the plug besides the spindle drive, as in power.py
cases = [.3 3e-4 1e-3; .5 6e-4 1.5e-3; .4 1.5e-3 1.5e-3];    % ohm, H, F: ASSUMED range
opt = odeset('MaxStep', 5e-5, 'RelTol', 1e-5, 'AbsTol', 1e-5);
for ps = [600 900 1500 2100]
    p = ps/.95 + 25 + aux; I = zeros(1,3);
    for k = 1:3
        r = cases(k,1); L = cases(k,2); C = cases(k,3);
        u = @(t,x) abs(325.3*sin(100*pi*t)) - x(2) - 1.6 - r*x(1);          % volts left for the choke
        f = @(t,x) [(x(1) > 0 || u(t,x) > 0) * u(t,x)/L; (max(x(1),0) - p/max(x(2),50))/C];
        [t,x] = ode23(f, [0 .28], [0; 310], opt);
        s = t >= .24; I(k) = sqrt(trapz(t(s), max(x(s,1),0).^2)/(t(end) - t(find(s,1))));
    end
    fprintf('spindle draws %4d W: plug %.1f to %.1f A\n', ps, min(I), max(I));
end
W = .985; D = .248; H = .609;                                % bay, m
for h = [10 6]                                               % W/m2K on each face, plywood 0.13 W/mK
    R = @(mm) 2/h + mm/1000/.13;
    UA = W*H/R(12) + W*H/R(18) + W*D/R(36) + W*D/R(18) + 2*D*H/R(12);
    q = @(ps,p48) 25 + .035*ps + p48*(1/.87 - 1) + 24 + 10.8 + 13;
    fprintf('closed bay, h %2d: %.0f K at 500 W, %.0f K at 2,000 W\n', h, q(500,120)/UA, q(2000,180)/UA);
end
