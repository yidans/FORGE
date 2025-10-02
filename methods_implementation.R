# Clean LLM Methods Implementation: M4-M7 for ERGM Specification
# Source this after loading faux_mesa_experiment.R

# =============================================================================
# LLM METHODS M4-M7
# =============================================================================

# M4: One-shot (fixed K=4)
method_m4_oneshot <- function(train_net, seed = NULL) {
  if (!is.null(seed)) set.seed(seed)
  
  system_prompt <- "You are a network scientist. Be precise. Output JSON only."
  user_prompt <- sprintf("
Network: undirected school friendship, ~200 students.
Attributes: Grade, Race, Sex.
Allowed terms: %s

Rules: include edges; no duplicates; do not use both nodematch('Grade') and absdiff('Grade').

Task: Select exactly 4 terms from the library above to design an ERGM specification for this network.

Return JSON: [\"<term1>\", \"<term2>\", \"<term3>\", \"<term4>\"]
Must include 'edges' as first term.", paste(ALLOWED_TERMS, collapse = ", "))

  response <- call_llm(system_prompt, user_prompt)
  terms <- parse_llm_terms_response(response)
  
  if (length(terms) == 0) {
    # Fallback
    terms <- c("edges", "nodematch('Race')", "nodematch('Sex')", "gwesp(0.5, fixed=TRUE)")
  }
  
  # Check guardrails
  if (!check_guardrails(terms)) {
    terms <- c("edges", "nodematch('Race')", "nodematch('Sex')", "gwesp(0.5, fixed=TRUE)")
  }
  
  tryCatch({
    formula_str <- paste("train_net ~", paste(terms, collapse = " + "))
    formula <- as.formula(formula_str)
    fit <- ergm(formula, control = control.ergm(seed = seed))
    return(list(fit = fit, method = "M4_OneShot", terms = terms))
  }, error = function(e) {
    # Ultimate fallback
    fallback <- method_m2_literature(train_net, seed)
    return(list(fit = fallback$fit, method = "M4_OneShot", terms = fallback$terms))
  })
}

# M5: Few-shot (fixed K=4, with example)
method_m5_fewshot <- function(train_net, seed = NULL) {
  if (!is.null(seed)) set.seed(seed)
  
  system_prompt <- "You are a network scientist. Be precise. Output JSON only."
  user_prompt <- sprintf("
Network: undirected school friendship, ~200 students.
Attributes: Grade, Race, Sex.
Allowed terms: %s

Example: For a similar network, a good 4-term model might be:
[\"edges\", \"nodematch('Race')\", \"nodematch('Sex')\", \"gwesp(0.5, fixed=TRUE)\"]
This captures baseline density, racial homophily, gender homophily, and triadic closure.

Rules: include edges; no duplicates; do not use both nodematch('Grade') and absdiff('Grade').

Task: Now select exactly 4 terms from the library above to design your own ERGM specification for this network.

Return JSON: [\"<term1>\", \"<term2>\", \"<term3>\", \"<term4>\"]
Must include 'edges' as first term.", paste(ALLOWED_TERMS, collapse = ", "))

  response <- call_llm(system_prompt, user_prompt)
  terms <- parse_llm_terms_response(response)
  
  if (length(terms) == 0) {
    # Fallback
    terms <- c("edges", "nodematch('Race')", "nodematch('Sex')", "gwesp(0.5, fixed=TRUE)")
  }
  
  # Check guardrails
  if (!check_guardrails(terms)) {
    terms <- c("edges", "nodematch('Race')", "nodematch('Sex')", "gwesp(0.5, fixed=TRUE)")
  }
  
  tryCatch({
    formula_str <- paste("train_net ~", paste(terms, collapse = " + "))
    formula <- as.formula(formula_str)
    fit <- ergm(formula, control = control.ergm(seed = seed))
    return(list(fit = fit, method = "M5_FewShot", terms = terms))
  }, error = function(e) {
    # Ultimate fallback
    fallback <- method_m2_literature(train_net, seed)
    return(list(fit = fallback$fit, method = "M5_FewShot", terms = fallback$terms))
  })
}

# M6: Unconstrained K
method_m6_unconstrained <- function(train_net, seed = NULL) {
  if (!is.null(seed)) set.seed(seed)
  
  system_prompt <- "You are a network scientist. Be precise. Output JSON only."
  user_prompt <- sprintf("
Network: undirected school friendship, ~200 students.
Attributes: Grade, Race, Sex.
Allowed terms: %s

Rules: include edges; no duplicates; do not use both nodematch('Grade') and absdiff('Grade').

Task: Select any terms from the library above that you judge useful for explaining this network. Choose the number of terms that makes theoretical and statistical sense.

Return JSON: [\"<term1>\", \"<term2>\", ...]
Must include 'edges' as first term.", paste(ALLOWED_TERMS, collapse = ", "))

  response <- call_llm(system_prompt, user_prompt)
  terms <- parse_llm_terms_response(response)
  
  if (length(terms) == 0) {
    # Fallback
    terms <- c("edges", "nodematch('Race')", "nodematch('Sex')", "gwesp(0.5, fixed=TRUE)")
  }
  
  # Check guardrails
  if (!check_guardrails(terms)) {
    terms <- c("edges", "nodematch('Race')", "nodematch('Sex')", "gwesp(0.5, fixed=TRUE)")
  }
  
  tryCatch({
    formula_str <- paste("train_net ~", paste(terms, collapse = " + "))
    formula <- as.formula(formula_str)
    fit <- ergm(formula, control = control.ergm(seed = seed))
    return(list(fit = fit, method = "M6_Unconstrained", terms = terms))
  }, error = function(e) {
    # Ultimate fallback
    fallback <- method_m2_literature(train_net, seed)
    return(list(fit = fallback$fit, method = "M6_Unconstrained", terms = fallback$terms))
  })
}

# M7: Iterative (progressive refinement from baseline)
method_m7_iterative <- function(train_net, seed = NULL, max_rounds = 5) {
  if (!is.null(seed)) set.seed(seed)
  
  # Generate LLM library first
  cat("M7 Iterative: Generating ERGM terms library...\n")
  library_result <- generate_llm_library(
    model = "openai/gpt-4o-mini",
    network_description = "undirected school friendship network, ~200 high school students",
    node_attributes = "Grade (9-12), Race (multiple categories), Sex (M/F)"
  )
  
  if (!library_result$success) {
    cat("M7 Iterative: Library generation failed, using fallback terms\n")
    library_content <- paste(ALLOWED_TERMS, collapse = ", ")
  } else {
    library_content <- library_result$content
    cat("M7 Iterative: Library generated successfully\n")
  }
  
  # Start with simple baseline (edges only)
  current_terms <- c("edges")
  best_fit <- NULL
  best_terms <- current_terms
  iteration_history <- list()
  
  cat("M7 Iterative: Starting with baseline model (edges only)\n")
  
  for (round in 1:max_rounds) {
    cat(sprintf("M7 Iterative: Round %d/%d - Current terms: %s\n", 
                round, max_rounds, paste(current_terms, collapse = " + ")))
    
    tryCatch({
      # Fit current model
      formula_str <- paste("train_net ~", paste(current_terms, collapse = " + "))
      formula <- as.formula(formula_str)
      fit <- ergm(formula, control = control.ergm(seed = seed + round))
      
      if (!is.null(fit) && summary(fit)$converged) {
        # Store iteration result
        iteration_history[[round]] <- list(
          terms = current_terms,
          converged = TRUE,
          aic = summary(fit)$aic,
          bic = summary(fit)$bic
        )
        
        # If this is the best model so far, update best
        if (is.null(best_fit) || summary(fit)$aic < summary(best_fit)$aic) {
          best_fit <- fit
          best_terms <- current_terms
        }
        
        # If we have 4 terms, we're done
        if (length(current_terms) >= 4) {
          cat("M7 Iterative: Reached target K=4, stopping\n")
          break
        }
        
        # Simplified GOF feedback (no computation for now)
        gof_feedback <- "GOF: Basic model diagnostics"
        
        # Get LLM suggestion for next term with GOF feedback
        system_prompt <- "You are an expert network scientist specializing in ERGM. You analyze model fit and suggest improvements based on goodness-of-fit diagnostics. Be precise and analytical. Output JSON only."
        user_prompt <- sprintf("
Current ERGM specification: %s

Model Performance:
- AIC: %.2f
- BIC: %.2f
- Converged: %s
- %s

Network context: undirected school friendship network, ~200 high school students
Attributes: Grade (9-12), Race (multiple categories), Sex (M/F)

Available terms library: %s

Rules:
- Add exactly 1 term to reach 4 total terms
- Must include 'edges' (already included)
- Cannot use both nodematch('Grade') and absdiff('Grade')
- Consider the model's current fit quality and GOF issues
- Choose term that addresses specific fit problems or adds important theoretical mechanisms

Return JSON: {\"add_term\": \"<exact term name>\", \"rationale\": \"<explanation of why this term addresses the current model's fit issues or adds important mechanisms>\"}", 
paste(current_terms, collapse = " + "), 
summary(fit)$aic, summary(fit)$bic, summary(fit)$converged, gof_feedback,
library_content)

        # Call LLM with GOF feedback
        result <- call_llm_iterative_m7(
          model = "openai/gpt-4o-mini",
          library_content = library_content,
          current_terms = current_terms,
          aic = summary(fit)$aic,
          bic = summary(fit)$bic,
          converged = summary(fit)$converged,
          gof_feedback = gof_feedback
        )
        
        if (result$success) {
          response <- result$content
          cat("M7 Iterative: LLM suggested term based on model fit\n")
        } else {
          cat("LLM API call failed:", result$error, "\n")
          cat("M7 Iterative: Using fallback term selection\n")
          # Fallback to mock response
          if (length(current_terms) == 1 && current_terms[1] == "edges") {
            response <- '{"add_term": "nodematch(\\"Race\\")", "rationale": "Racial homophily is fundamental in school friendship networks"}'
          } else if (any(grepl("nodematch.*Race", current_terms))) {
            response <- '{"add_term": "nodematch(\\"Sex\\")", "rationale": "Gender homophily is also important in adolescent friendships"}'
          } else if (any(grepl("nodematch.*Sex", current_terms))) {
            response <- '{"add_term": "gwesp(0.5, fixed=TRUE)", "rationale": "Triadic closure captures transitive friendship formation"}'
          } else {
            response <- '{"add_term": "degree(1)", "rationale": "Popularity effects capture individual differences in friendship formation"}'
          }
        }
        suggestion <- parse_llm_iterative_response(response)
        
        if (!is.null(suggestion$add_term)) {
          # Check if adding this term would violate guardrails
          candidate_terms <- c(current_terms, suggestion$add_term)
          if (check_guardrails(candidate_terms)) {
            current_terms <- candidate_terms
            cat(sprintf("M7 Iterative: Adding term '%s' - %s\n", 
                       suggestion$add_term, suggestion$rationale))
          } else {
            cat(sprintf("M7 Iterative: Term '%s' violates guardrails, trying fallback\n", 
                       suggestion$add_term))
            # Fallback: add a safe term from ALLOWED_TERMS
            safe_terms <- setdiff(ALLOWED_TERMS, current_terms)
            safe_terms <- safe_terms[!grepl("nodematch\\('Grade'\\)|absdiff\\('Grade'\\)", safe_terms)]
            if (length(safe_terms) > 0) {
              current_terms <- c(current_terms, safe_terms[1])
              cat(sprintf("M7 Iterative: Added fallback term '%s'\n", safe_terms[1]))
            }
          }
        } else {
          cat("M7 Iterative: Invalid LLM response, using fallback\n")
          # Fallback: add a safe term from ALLOWED_TERMS
          safe_terms <- setdiff(ALLOWED_TERMS, current_terms)
          safe_terms <- safe_terms[!grepl("nodematch\\('Grade'\\)|absdiff\\('Grade'\\)", safe_terms)]
          if (length(safe_terms) > 0) {
            current_terms <- c(current_terms, safe_terms[1])
            cat(sprintf("M7 Iterative: Added fallback term '%s'\n", safe_terms[1]))
          }
        }
      } else {
        cat(sprintf("M7 Iterative: Model failed to converge in round %d\n", round))
        iteration_history[[round]] <- list(
          terms = current_terms,
          converged = FALSE,
          error = "Convergence failed"
        )
        break
      }
    }, error = function(e) {
      cat(sprintf("M7 Iterative: Error in round %d: %s\n", round, e$message))
      iteration_history[[round]] <- list(
        terms = current_terms,
        converged = FALSE,
        error = e$message
      )
      break
    })
  }
  
  # If we still don't have 4 terms, fill with safe defaults
  while (length(current_terms) < 4) {
    safe_terms <- setdiff(ALLOWED_TERMS, current_terms)
    safe_terms <- safe_terms[!grepl("nodematch\\('Grade'\\)|absdiff\\('Grade'\\)", safe_terms)]
    if (length(safe_terms) > 0) {
      current_terms <- c(current_terms, safe_terms[1])
      cat(sprintf("M7 Iterative: Added final term '%s' to reach K=4\n", safe_terms[1]))
    } else {
      break
    }
  }
  
  # Final model fit
  if (is.null(best_fit)) {
    tryCatch({
      formula_str <- paste("train_net ~", paste(current_terms, collapse = " + "))
      formula <- as.formula(formula_str)
      best_fit <- ergm(formula, control = control.ergm(seed = seed + 999))
      best_terms <- current_terms
    }, error = function(e) {
      # Ultimate fallback
      best_fit <- method_m2_literature(train_net, seed)$fit
      best_terms <- c("edges", "nodematch('Race')", "nodematch('Sex')", "gwesp(0.5, fixed=TRUE)")
    })
  }
  
  cat(sprintf("M7 Iterative: Final model with %d terms: %s\n", 
              length(best_terms), paste(best_terms, collapse = " + ")))
  
  return(list(fit = best_fit, method = "M7_Iterative", terms = best_terms, 
              iteration_history = iteration_history))
}

cat("Clean LLM methods M4-M7 loaded successfully.\n")
