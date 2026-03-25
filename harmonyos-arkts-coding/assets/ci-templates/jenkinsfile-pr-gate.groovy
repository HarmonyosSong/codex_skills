pipeline {
  agent any

  environment {
    ARKTS_GUARDRAIL_POLICY = 'error-only'
    ARKTS_GUARDRAIL_MAX_FINDINGS = '200'
  }

  stages {
    stage('Checkout') {
      steps {
        checkout scm
      }
    }

    stage('ArkTS Skill PR Gate') {
      steps {
        sh 'bash ~/.codex/skills/harmonyos-arkts-coding/scripts/ci/arkts_skill_ci_gate.sh "$WORKSPACE"'
      }
    }
  }

  post {
    always {
      archiveArtifacts artifacts: '.ci-artifacts/arkts-skill/**', allowEmptyArchive: true
    }
  }
}
