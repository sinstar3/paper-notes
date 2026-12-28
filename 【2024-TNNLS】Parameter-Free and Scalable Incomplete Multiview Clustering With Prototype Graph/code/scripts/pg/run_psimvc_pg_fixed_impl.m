function run_psimvc_pg_fixed_impl(input_file, output_dir, official_dir)
% Run untouched upstream solver; wrapper controls inputs and saves diagnostics.
addpath(official_dir);
load(input_file, 'cases', 'num_clusters');
num_clusters = double(num_clusters);
% Avoid starting a worker pool; upstream parfor remains unchanged.
parallel_settings = parallel.Settings;
parallel_settings.Pool.AutoCreate = false;
records = cell(numel(cases),1);
for c = 1:numel(cases)
    item = cases{c};
    X = item.views;
    ind = double(item.available);
    n = size(ind,1);
    if strcmp(item.normalization, 'official_l2')
        for v = 1:numel(X)
            X{v} = NormalizeData(X{v});
        end
    end
    for v = 1:numel(X)
        assert(all(all(X{v}(:,ind(:,v)==0)==0)), 'Hidden data must be zero');
        assert(all(isfinite(X{v}(:))), 'Input must be finite');
    end
    % Upstream only reads Y for sample count and class count, never memberships.
    dummy_Y = mod((0:n-1)', num_clusters) + 1;
    tic;
    [F,~,A,W,Z,iter,obj,alpha] = missingalgo_qp(X,dummy_Y,num_clusters,num_clusters,ind);
    fit_seconds = toc;
    assert(all(isfinite(F(:))) && all(isfinite(Z(:))));
    F = F ./ repmat(sqrt(sum(F.^2,2)),1,num_clusters);
    assert(all(isfinite(F(:))));
    predictions = zeros(n,20);
    for rep = 1:20
        rng(rep-1,'twister');
        predictions(:,rep) = kmeans(F,num_clusters,'MaxIter',1000, ...
            'Replicates',20,'EmptyAction','singleton');
    end
    stopped_relative = iter>1 && abs((obj(end-1)-obj(end))/obj(end-1))<1e-3;
    output_file = fullfile(output_dir,sprintf('case_%02d.mat',c));
    save(output_file,'predictions','F','A','W','Z','iter','obj','alpha', ...
        'fit_seconds','stopped_relative','item','-v7');
    records{c} = struct('case',c,'mask_seed',item.mask_seed, ...
        'permutation_seed',item.permutation_seed,'normalization',item.normalization, ...
        'iterations',iter,'fit_seconds',fit_seconds,'stopped_relative',stopped_relative);
    fprintf('case=%d mask=%d permutation=%d normalization=%s iter=%d seconds=%.3f\n', ...
        c,item.mask_seed,item.permutation_seed,item.normalization,iter,fit_seconds);
end
fid=fopen(fullfile(output_dir,'matlab_records.json'),'w');
fprintf(fid,'%s',jsonencode(records)); fclose(fid);
end
