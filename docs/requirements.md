# Working Requirements

> These are working test assumptions derived from exploratory use of the demo site, not official requirements supplied by the application owner. Confirm ambiguous behaviour before raising defects.

| ID | Area | Working requirement |
|---|---|---|
| FR-01 | Registration | A visitor can register with valid required details. |
| FR-02 | Registration | The application validates required fields, email format, duplicate email, password confirmation, and minimum password length. |
| FR-03 | Login | A registered user can log in with valid credentials; invalid credentials are rejected with feedback. |
| FR-04 | Logout | A logged-in user can log out successfully. |
| FR-05 | Search | A visitor can search for products and receive matching results or a no-results message. |
| FR-06 | Product details | A visitor can open a product page and view product information, price, stock, quantity control, and Add to Cart action. |
| FR-07 | Product quantity | Positive whole-number quantities can be added to the cart; invalid values should be handled safely. Exact rules require confirmation. |
| FR-08 | Shopping cart | A visitor/user can view products added to the shopping cart. |
| FR-09 | Shopping cart | A cart item quantity can be updated and the subtotal/total recalculated. |
| FR-10 | Shopping cart | A selected cart item can be removed; an empty cart state is shown when no items remain. |
| FR-11 | Shopping cart | Multiple different products can appear as separate cart items. |
| FR-12 | Navigation | Product category breadcrumbs and browser navigation should lead to the corresponding pages. |

## Requirement gaps to clarify
- Whether cart contents should remain visible after logout and how guest/account carts are merged.
- Whether quantity `0` in the cart is intentionally treated as removal.
- Whether negative cart quantity should be rejected with validation rather than removing the item.
- Whether fractional quantities are invalid and what exact validation message should be shown.
- Whether the product detail price is expected to update immediately on quantity change or only after Add to Cart.
- Search behaviour for reordered words, multiple spaces, punctuation, and separators.
- Maximum permitted quantity and stock-limit behaviour.
