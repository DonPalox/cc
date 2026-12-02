import { expect, test } from '@playwright/test';

const EXERCISE_ZERO_SOLUTION = `from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.h(0)
qc.z(0)
qc.h(0)

def two_path_prob(a1: complex, a2: complex):
    return (float(abs(a1 + a2) ** 2), float(abs(a1) ** 2 + abs(a2) ** 2))
`;

test('multi-role golden path: instructor cohort -> learner onboarding/lesson/practice (no flashcards) -> drill-down', async ({
  page,
}) => {
  test.setTimeout(90_000);
  // 1. Flow A: Bootstrap first instructor profile (automatic register mode on fresh DB)
  await page.goto('/');
  await expect(page.locator('#auth-username')).toBeVisible();

  await page.locator('#auth-username').fill('prof_e2e');
  await page.locator('#auth-display-name').fill('Prof E2E');
  await page.locator('#auth-password').fill('testpass123');
  await page.locator('form button[type="submit"]').click();

  await expect(page.locator('#main-content')).toBeVisible();

  // Navigate to Instructor view & create cohort E2E101
  const nav = page.locator('header nav');
  await nav.getByRole('button', { name: /Cohorte|Cohort|Instructor/i }).click();

  await page.getByRole('button', { name: /Nueva cohorte|New Cohort/i }).click();
  await page.locator('#create-cohort-name').fill('Quantum E2E 2026');
  await page.locator('#create-cohort-code').fill('E2E101');
  await page
    .locator('form')
    .filter({ has: page.locator('#create-cohort-name') })
    .getByRole('button', { name: /Crear cohorte|Create Cohort/i })
    .click();

  await expect(page.locator('[role="status"]').filter({ hasText: 'E2E101' })).toBeVisible();

  // Log out to test learner registration into cohort E2E101
  await page.locator('header').getByRole('button', { name: /Salir|Log out|Sign out|Cerrar/i }).click();
  await expect(page.locator('#auth-username')).toBeVisible();

  // 2. Flow B: Switch to register mode, create learner in E2E101
  await page.locator('form button.btn-secondary').click();
  await expect(page.locator('#auth-display-name')).toBeVisible();

  const learnerRadio = page.locator('input[type="radio"][name="role"][value="learner"]');
  if (await learnerRadio.isVisible()) {
    await learnerRadio.check();
  }

  await page.locator('#auth-username').fill('ana_e2e');
  await page.locator('#auth-display-name').fill('Ana E2E');
  await page.locator('#auth-password').fill('learner123');
  await page.locator('#auth-cohort-code').fill('E2E101');
  await page.locator('form button[type="submit"]').click();

  await expect(page.locator('#main-content')).toBeVisible();

  // Verify Phase 4 Daily Study Queue ("Hoy en QuantaAtlas") renders with zero Flashcards
  const dailyQueueSection = page.locator('[aria-labelledby="daily-queue-heading"]');
  await expect(dailyQueueSection).toBeVisible();
  await expect(dailyQueueSection).not.toContainText(/flashcards/i);

  // Verify Phase 4 Verifiable Portfolio & Certificate dialog with SHA-256/FNV digest
  await page.getByRole('button', { name: /Portafolio y Certificado|Portfolio & Certificate/i }).click();
  const certDialog = page.locator('dialog.certificate-dialog[open]');
  await expect(certDialog).toBeVisible();
  await expect(certDialog.locator('[data-testid="portfolio-digest"]')).toHaveText(
    /^(sha256|fnv1a):[0-9a-f]+$/,
  );
  await page.keyboard.press('Escape');
  await expect(certDialog).toHaveCount(0);

  // Verify Phase 4 Ctrl+K Global Search (no Flashcards) & direct navigation
  await page.keyboard.press('ControlOrMeta+k');
  const searchDialog = page.locator('dialog.search-dialog[open]');
  await expect(searchDialog).toBeVisible();
  await searchDialog.locator('#global-search-input').fill('Surface');
  const searchOptions = searchDialog.locator('[role="option"]');
  await expect(searchOptions.first()).toBeVisible({ timeout: 10_000 });
  await expect(searchDialog).not.toContainText(/flashcards/i);
  await searchOptions.first().click();
  await expect(searchDialog).toHaveCount(0);

  // Return to Curriculum Map to run the onboarding diagnostic & lesson walkthrough
  await nav.getByRole('button', { name: /Mapa Curricular|Curriculum Map/i }).click();
  await expect(dailyQueueSection).toBeVisible();

  // Open Onboarding Diagnostic modal, answer all 8 diagnostic items, and open recommended lesson
  await page
    .getByRole('button', {
      name: /Diagnóstico de nivelación|Placement diagnostic|Ruta personalizada|Personalized path/i,
    })
    .click();

  const diagDialog = page.locator('dialog[open]');
  await expect(diagDialog).toBeVisible();

  const diagQuestionNames = [
    'diag-1-interference',
    'diag-2-bra',
    'diag-3-unitary',
    'diag-4-tensor',
    'diag-5-phase',
    'diag-6-kickback',
    'diag-7-density',
    'diag-8-qiskit2',
  ];
  for (const qName of diagQuestionNames) {
    await diagDialog.locator(`input[type="radio"][name="${qName}"]`).first().check();
  }

  await diagDialog
    .getByRole('button', { name: /Calcular mi Ruta Recomendada|Compute My Recommended Path/i })
    .click();

  await expect(diagDialog.getByText(/Diagnóstico completado|Diagnostic complete/i)).toBeVisible();
  await diagDialog
    .getByRole('button', { name: /Ir a mi lección recomendada|Open Recommended Lesson/i })
    .click();

  const studyPrereqBtn = page.getByRole('button', {
    name: /Estudiar esta lección|Study this lesson/i,
  });
  await expect(studyPrereqBtn.or(page.locator('#lesson-tab-theory'))).toBeVisible();
  if (await studyPrereqBtn.isVisible()) {
    await studyPrereqBtn.click();
  }

  // Verify Lesson view: Theory (KaTeX), Lab tab, and Quiz tab
  await expect(page.locator('#lesson-tab-theory')).toBeVisible();
  const theoryPanel = page.locator('[role="tabpanel"][aria-labelledby="lesson-tab-theory"]');
  await expect(theoryPanel.locator('.katex').first()).toBeVisible();

  await page.locator('#lesson-tab-lab').click();
  const labPanel = page.locator('[role="tabpanel"][aria-labelledby="lesson-tab-lab"]');
  await expect(labPanel).toBeVisible();

  await page.locator('#lesson-tab-quiz').click();
  const quizPanel = page.locator('[role="tabpanel"][aria-labelledby="lesson-tab-quiz"]');
  await expect(quizPanel).toBeVisible();

  // Answer every tier-1 radio group, then any dynamically revealed tier-2 follow-up radio group
  const answeredGroups = new Set<string>();
  for (let pass = 0; pass < 2; pass++) {
    const radios = quizPanel.locator('input[type="radio"]');
    const count = await radios.count();
    for (let i = 0; i < count; i++) {
      const r = radios.nth(i);
      const name = await r.getAttribute('name');
      if (name && !answeredGroups.has(name)) {
        answeredGroups.add(name);
        await r.check();
      }
    }
  }

  await quizPanel.getByRole('button', { name: /Evaluar|Submit Quiz/i }).click();
  await expect(quizPanel.locator('.impact-pill').filter({ hasText: '%' })).toBeVisible();

  // Navigate to Practice view and assert NO Flashcards tab exists
  await nav.getByRole('button', { name: /Práctica|Practice/i }).click();
  await expect(page.getByRole('tab', { name: /flashcards/i })).toHaveCount(0);

  // Ensure Exercise 0 is selected, replace CodeMirror buffer with valid Qiskit solution, and grade
  const editorContent = page.locator('.cm-content').first();
  await expect(editorContent).toBeVisible();
  await editorContent.click();
  await page.keyboard.press('ControlOrMeta+a');
  await page.keyboard.press('Backspace');
  await page.keyboard.insertText(EXERCISE_ZERO_SOLUTION);

  await page.getByRole('button', { name: /Verificar Código|Verify Code|Grade Code/i }).click();
  await expect(page.locator('.impact-pill').filter({ hasText: '✓' }).first()).toBeVisible({
    timeout: 30_000,
  });

  // Log out learner
  await page.locator('header').getByRole('button', { name: /Salir|Log out|Sign out|Cerrar/i }).click();
  await expect(page.locator('#auth-username')).toBeVisible();

  // 3. Flow C: Log back in as prof_e2e, filter cohort E2E101, and inspect ana_e2e
  await page.locator('#auth-username').fill('prof_e2e');
  await page.locator('#auth-password').fill('testpass123');
  await page.locator('form button[type="submit"]').click();

  await nav.getByRole('button', { name: /Cohorte|Cohort|Instructor/i }).click();

  const cohortSelect = page.locator('#instructor-cohort-filter');
  await expect(cohortSelect).toBeVisible();
  const matchingOption = cohortSelect.locator('option', { hasText: 'E2E101' }).first();
  const cohortId = await matchingOption.getAttribute('value');
  expect(cohortId).toBeTruthy();
  await cohortSelect.selectOption(cohortId!);

  const anaRow = page.locator('table.hw-table tbody tr').filter({ hasText: 'ana_e2e' });
  await expect(anaRow).toBeVisible();
  await expect(anaRow).toContainText('1/');

  await anaRow.getByRole('button', { name: /Inspeccionar|Inspect/i }).click();
  const detailDialog = page.locator('dialog[open]');
  await expect(detailDialog).toBeVisible();
  await expect(detailDialog.locator('#learner-detail-title')).toContainText('Ana E2E (@ana_e2e)');

  await page.keyboard.press('Escape');
  await expect(detailDialog).toHaveCount(0);
});
