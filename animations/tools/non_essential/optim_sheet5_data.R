# Sheet 5 (LMU Optimization in ML, WS 2024/25, "Golden Ratio, Brent's Method"): the exact data of the sheet.
# R's set.seed(123) stream cannot be reproduced from numpy, so the 50 points are generated here once and saved as
# CSV; the scenes read it through scenes/_optim.py. Prints the sheet's golden ratio result, which the Python port
# must match (golden ratio -2.45898 29.91294; Brent -2.409456 29.903281 and coordinate-wise GR ending at
# -2.124612 1.583592 are checked by optim_check.py), and writes the evaluation trace of R's optimize().
# Run from animations/ (about 1 s):
#   Rscript tools/non_essential/optim_sheet5_data.R

set.seed(123)
X = matrix(runif(100), ncol = 2)
y = -((X %*% c(-1, 1) + rnorm(50, 0, 0.1) < 0) * 2 - 1)
out = data.frame(x1 = sprintf("%.17g", X[, 1]), x2 = sprintf("%.17g", X[, 2]), y = as.integer(y))
dir.create("data", showWarnings = FALSE)
write.csv(out, "data/optim_sheet5_svm.csv", row.names = FALSE, quote = FALSE)

# the sheet's objective (linear SVM, no intercept, lambda = 1) and its golden ratio search, copied from the solution
f <- function(theta) theta %*% theta + sum(sapply(1 - y * (X %*% theta), function(x) max(x, 0)))
ft1 <- function(theta_1) f(c(theta_1, 2))
phi = (sqrt(5) - 1) / 2
gr <- function(f, lx = -3, rx = 3, abs_error = 0.01) {
  fbest_old = Inf; xbest_old = Inf; xbest = NA
  dist = rx - lx
  cx = c(lx + (1 - phi) * dist, rx - (1 - phi) * dist)
  while (TRUE) {
    fcx1 = f(cx[1]); fcx2 = f(cx[2])
    if (fcx1 < fcx2) { fbest = fcx1; xbest = cx[1]; rx = cx[2]; cx[2] = cx[2] - (cx[1] - lx) }
    else { fbest = fcx2; xbest = cx[2]; lx = cx[1]; cx[1] = cx[1] + (rx - cx[2]) }
    cx = sort(cx)
    if (abs(xbest_old - xbest) < abs_error) return(c(xbest, fbest))
    fbest_old = fbest; xbest_old = xbest
  }
}
print(gr(ft1))

# the safeguarded Brent of R's optimize() (Brent 1973 / Forsythe-Malcolm-Moler fmin, named by the lecture), with the
# same 0.01 accuracy: every point it evaluates, in order, for the repaired side of the comparison in the video
evals = c()
ft1_rec <- function(t) { evals <<- c(evals, t); ft1(t) }
res = optimize(ft1_rec, c(-3, 3), tol = 0.01)
write.csv(data.frame(k = seq_along(evals), theta1 = sprintf("%.17g", evals),
                     f = sprintf("%.17g", sapply(evals, ft1))),
          "data/optim_sheet5_optimize_trace.csv", row.names = FALSE, quote = FALSE)
print(c(res$minimum, res$objective, length(evals)))
